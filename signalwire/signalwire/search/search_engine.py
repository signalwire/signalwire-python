"""
Copyright (c) 2025 SignalWire

This file is part of the SignalWire SDK.

Licensed under the MIT License.
See LICENSE file in the project root for full license information.
"""

import sqlite3
import json
import math
import warnings
from typing import Any, Protocol, TYPE_CHECKING, runtime_checkable

from signalwire.core.logging_config import get_logger
from signalwire.search.models import document_key

# NDArray is the runtime numpy array type when available, else Any; typed Any
# because the fallback makes the two branches incompatible to mypy.
NDArray: Any
if TYPE_CHECKING:
    import numpy as np
    from sklearn.metrics.pairwise import cosine_similarity
else:
    try:
        import numpy as np
        from sklearn.metrics.pairwise import cosine_similarity

        NDArray = np.ndarray
    except ImportError:
        np = None
        cosine_similarity = None
        NDArray = Any  # Fallback type for when numpy is not available

logger = get_logger(__name__)

# Smallest candidate pool the post-processing pipeline is allowed to work with.
# Everything in _process_candidates — agreement boost, content dedup, filename
# diversity, match-type quotas — is computed across the pool, so a pool that
# shrinks with `count` makes scores and ordering depend on how many results
# were requested. 30 keeps the pool constant for every count up to 10, which
# covers real callers (the shipped agents ask for 3-6).
MIN_CANDIDATE_POOL = 30

# Window the diversity stages rank over, before the caller's `count` truncates.
# Fixed for the same reason the pool is floored: these stages reorder the head
# of the list relative to how many slots they are given, so deriving it from
# `count` made the ranking depend on how many results were asked for.
DIVERSITY_WINDOW = 10


def _chunk_metadata(metadata: dict[str, Any] | None) -> dict[str, Any]:
    """A result's metadata with the chunk's own keys visible at the top.

    The sqlite backend returns a chunk's metadata under ``metadata["metadata"]``,
    beside the filename, section and tags it keeps in columns; pgvector returns
    it flat. The rules that read chunk metadata (which document a chunk belongs
    to, its rank weight, whether it is a retrieval alias) read this view, so they
    mean the same on every backend. Where a key is in both, the outer one wins.
    """
    if not metadata:
        return {}
    inner = metadata.get("metadata")
    if isinstance(inner, dict):
        return {**inner, **metadata}
    return metadata


def _result_document(result: dict[str, Any]) -> str | None:
    """document_key() of a result's chunk, on any backend."""
    return document_key(_chunk_metadata(result.get("metadata")))


def _is_retrieval_alias(metadata: dict[str, Any] | None) -> bool:
    """Whether a chunk is marked ``retrieval_alias: true`` (the JSON boolean)."""
    return _chunk_metadata(metadata).get("retrieval_alias") is True


@runtime_checkable
class SearchBackend(Protocol):
    """Your own storage, ranked by SearchEngine's pipeline.

    Pass an object with these members as ``SearchEngine(backend=obj)``.
    SearchEngine asks it for candidates, then scores, boosts, dedupes,
    diversifies and truncates them exactly as it does for the sqlite and
    pgvector backends. The backend decides which rows a query may see, so
    scoping, filtering and access control stay in your own storage layer.

    ``config`` is the index's configuration. SearchEngine reads
    ``embedding_dimensions``, and ``query_stopwords`` either at the top
    level or under ``metadata``.

    ``fetch_candidates()`` returns up to ``count`` raw candidates. Each one is
    a dict with ``id``, ``content``, ``metadata`` (``filename``, ``section``,
    ``tags`` and any custom keys), ``search_type``, ``sources`` (source name
    to True) and ``source_scores`` (source name to raw score). A candidate the
    vector search matched also has ``vector_score`` and ``vector_distance``.
    Apply ``similarity_threshold`` to raw vector scores before merging
    sources. SearchEngine then keeps only the candidates whose metadata
    ``tags`` include at least one of ``tags``, so a backend may filter more
    strictly, on all of them for example, but not more loosely.

    ``get_stats()`` returns whatever statistics your storage reports.

    Rules that read a chunk's own metadata (``document``, ``url`` and
    ``source``, ``rank_weight``, ``retrieval_alias``) also look in a dict under
    ``metadata["metadata"]``, where the sqlite backend keeps it; a key at the
    top wins.

    A backend may also have ``fetch_best_chunks(query_vector, documents,
    tags=None)``, which lets a retrieval alias resolve to a chunk that isn't
    among the candidates. For each document key in ``documents`` it returns
    that document's chunk most similar to ``query_vector``, leaving out chunks
    marked ``retrieval_alias`` and applying ``tags`` as ``fetch_candidates``
    does, each as a candidate with ``vector_score``. Without it, an alias
    resolves only to a chunk of its document among the candidates.
    """

    config: dict[str, Any]

    def fetch_candidates(
        self,
        query_vector: list[float],
        enhanced_text: str,
        count: int,
        similarity_threshold: float = 0.0,
        tags: list[str] | None = None,
        original_query: str | None = None,
    ) -> list[dict[str, Any]]:
        """Return up to ``count`` raw candidates for a query."""
        ...

    def get_stats(self) -> dict[str, Any]:
        """Return statistics about the stored index."""
        ...


class SearchEngine:
    """Hybrid search engine for vector and keyword search"""

    def __init__(
        self,
        backend: "str | SearchBackend" = "sqlite",
        index_path: str | None = None,
        connection_string: str | None = None,
        collection_name: str | None = None,
        model: Any = None,
    ):
        """
        Initialize search engine

        Args:
            backend: Storage backend: 'sqlite', 'pgvector', or an object with
                the SearchBackend members, for your own storage
            index_path: Path to .swsearch file (for sqlite backend)
            connection_string: PostgreSQL connection string (for pgvector backend)
            collection_name: Collection name (for pgvector backend)
            model: Optional sentence transformer model
        """
        self.model = model
        self._backend: SearchBackend | None

        if not isinstance(backend, str):
            if index_path or connection_string or collection_name:
                raise ValueError(
                    "index_path, connection_string and collection_name are for the "
                    "sqlite and pgvector backends; a backend object has its own storage"
                )
            missing = [
                name
                for name in ("fetch_candidates", "get_stats")
                if not callable(getattr(backend, name, None))
            ]
            if not isinstance(getattr(backend, "config", None), dict):
                missing.append("config (a dict)")
            if missing:
                raise TypeError(
                    f"A backend object needs {', '.join(missing)}; see SearchBackend"
                )
            self.backend = "custom"
            self._backend = backend
            self.config = backend.config
            self.embedding_dim = int(self.config.get("embedding_dimensions", 768))
            return

        self.backend = backend

        if backend == "sqlite":
            if not index_path:
                raise ValueError("index_path is required for sqlite backend")
            self.index_path = index_path
            self.config = self._load_config()
            self.embedding_dim = int(self.config.get("embedding_dimensions", 768))
            self._backend = None  # SQLite uses direct connection
        elif backend == "pgvector":
            if not connection_string or not collection_name:
                raise ValueError(
                    "connection_string and collection_name are required for pgvector backend"
                )
            from .pgvector_backend import PgVectorSearchBackend

            self._backend = PgVectorSearchBackend(connection_string, collection_name)
            self.config = self._backend.config
            self.embedding_dim = int(self.config.get("embedding_dimensions", 768))
        else:
            raise ValueError(
                f"Invalid backend '{backend}'. Must be 'sqlite', 'pgvector' "
                "or a SearchBackend object"
            )

    @property
    def query_stopwords(self) -> list[str]:
        """Terms the index was built to drop from queries; see drop_corpus_terms.

        SQLite indexes keep them in the config table as a JSON list, pgvector
        collections in collection_config.metadata. A missing or malformed value
        means none, never an error: older indexes simply have no such key.
        """
        config: dict[str, Any] = getattr(self, "config", None) or {}
        raw: Any = config.get("query_stopwords")
        if raw is None and isinstance(config.get("metadata"), dict):
            raw = config["metadata"].get("query_stopwords")
        if isinstance(raw, str):
            try:
                raw = json.loads(raw)
            except ValueError:
                return []
        if not isinstance(raw, list):
            return []
        return [t for t in raw if isinstance(t, str) and t.strip()]

    def _load_config(self) -> dict[str, str]:
        """Load index configuration"""
        conn = None
        try:
            conn = sqlite3.connect(self.index_path)
            cursor = conn.cursor()
            cursor.execute("SELECT key, value FROM config")
            return dict(cursor.fetchall())
        except Exception as e:
            logger.error(f"Error loading config from {self.index_path}: {e}")
            return {}
        finally:
            if conn:
                conn.close()

    def search(
        self,
        query_vector: list[float],
        enhanced_text: str,
        count: int = 3,
        similarity_threshold: float = 0.0,
        tags: list[str] | None = None,
        keyword_weight: float | None = None,
        original_query: str | None = None,
    ) -> list[dict[str, Any]]:
        """
        Unified hybrid search: backends fetch candidates, SearchEngine post-processes.

        Flow is backend-agnostic:
          1. fetch_candidates(k = count * search_multiplier)  — per-source signals
          2. _process_candidates                              — score / boost / dedupe / diversity
          3. return top `count`

        Backends (sqlite, pgvector, future) only implement candidate fetching.
        All quality logic (max-signal scoring with agreement boost, exact-match
        boosting, content dedup, filename diversity, match-type diversity) runs
        once here and therefore applies to every backend uniformly.

        Args:
            query_vector: Embedding vector for the query
            enhanced_text: Processed query text for keyword search
            count: Number of results to return
            similarity_threshold: Minimum similarity score (applied to raw vector
                pre-merge so the threshold is intuitive)
            tags: Filter by tags
            keyword_weight: Deprecated, and has no effect. Scoring is
                max-signal-wins with an agreement boost, so there's no keyword
                weight to set. Passing a value emits a DeprecationWarning.
            original_query: Original query for exact matching / filename match

        Returns:
            List of search results with scores and metadata
        """
        if keyword_weight is not None:
            warnings.warn(
                "keyword_weight has no effect and is deprecated: results are scored by "
                "their strongest signal, with a boost when signals agree.",
                DeprecationWarning,
                stacklevel=2,
            )
        # Fallback: if sqlite backend and numpy/sklearn unavailable, skip the
        # unified pipeline entirely and return keyword-only results directly.
        # The fallback results don't have per-source signal structure, so the
        # post-processing pipeline would choke on them.
        if self.backend == "sqlite" and (not np or not cosine_similarity):
            logger.warning(
                "NumPy or scikit-learn not available. Using keyword search only."
            )
            return self._keyword_search_only(enhanced_text, count, tags, original_query)

        # Pool size: always over-fetch so diversity has room to work.
        #
        # FLOORED, because a pool proportional to `count` alone made `count`
        # reorder results instead of merely truncating them. Every step in
        # _process_candidates reads the whole pool: the agreement boost (+0.1
        # per extra source) only fires if BOTH signals surfaced the document,
        # and filename-diversity decay depends on which chunk of a file ranks
        # first. Shrink the pool and a document can lose its keyword signal,
        # lose the boost, and score lower.
        #
        # Measured on the shipped docs index, query "record_call":
        #   count=1 -> 0.600  "To record inbound calls, add the record_call…"
        #   count=2 -> 0.447  "Section 133"
        #   count=3 -> 0.447  "Section 133"
        #   count=4 -> 0.700  "Call Recording"   <- the right doc, at last
        # Asking for MORE results changed which document came FIRST, and the
        # caller's quality gate reads that score to decide whether the answer
        # was found at all.
        #
        # A floor makes the candidate set - and therefore the scores - stable
        # across the counts anyone actually asks for, so `count` truncates a
        # fixed ranking again.
        search_multiplier = 3
        pool_size = max(count * search_multiplier, MIN_CANDIDATE_POOL)

        candidates = self._fetch_candidates(
            query_vector=query_vector,
            enhanced_text=enhanced_text,
            count=pool_size,
            similarity_threshold=similarity_threshold,
            tags=tags,
            original_query=original_query,
        )

        return self._process_candidates(
            candidates=candidates,
            count=count,
            similarity_threshold=similarity_threshold,
            tags=tags,
            original_query=original_query,
            query_vector=query_vector,
        )

    def _fetch_candidates(
        self,
        query_vector: list[float],
        enhanced_text: str,
        count: int,
        similarity_threshold: float = 0.0,
        tags: list[str] | None = None,
        original_query: str | None = None,
    ) -> list[dict[str, Any]]:
        """Dispatch candidate fetching to the active backend.

        Returns a list of raw candidates (not yet scored/deduped/diversified).
        Each candidate has at minimum: id, content, metadata, sources,
        source_scores. Candidates matched by vector also have vector_score
        and vector_distance.
        """
        # pgvector and backend objects fetch their own candidates
        if self._backend is not None:
            return self._backend.fetch_candidates(
                query_vector=query_vector,
                enhanced_text=enhanced_text,
                count=count,
                similarity_threshold=similarity_threshold,
                tags=tags,
                original_query=original_query,
            )

        # sqlite path: available only when numpy + sklearn are installed
        if not np or not cosine_similarity:
            logger.warning(
                "NumPy or scikit-learn not available. Using keyword search only."
            )
            # Keyword-only fallback returns FINAL results, not raw candidates.
            # Caller detects this by inspecting the shape.
            return self._keyword_search_only(enhanced_text, count, tags, original_query)

        try:
            query_array = np.array(query_vector).reshape(1, -1)
        except Exception as e:
            logger.error(f"Error converting query vector: {e}")
            return self._keyword_search_only(enhanced_text, count, tags, original_query)

        # Run all source searches
        vector_results = self._vector_search(query_array, count)
        # Apply similarity threshold on raw vector scores before merging
        # (keeps threshold intuitive: "vector similarity >= N")
        if similarity_threshold > 0:
            vector_results = [
                r for r in vector_results if r.get("score", 0) >= similarity_threshold
            ]

        filename_results = self._filename_search(original_query or enhanced_text, count)
        metadata_results = self._metadata_search(original_query or enhanced_text, count)
        keyword_results = self._keyword_search(enhanced_text, count, original_query)

        logger.debug(
            f"sqlite fetch_candidates: vector={len(vector_results)}, "
            f"filename={len(filename_results)}, metadata={len(metadata_results)}, "
            f"keyword={len(keyword_results)}"
        )

        candidates: dict[Any, dict[str, Any]] = {}

        # Vector first (primary signal)
        for r in vector_results:
            cid = r["id"]
            candidates[cid] = r
            candidates[cid]["vector_score"] = r["score"]
            candidates[cid]["vector_distance"] = 1 - r["score"]
            candidates[cid]["sources"] = {"vector": True}
            candidates[cid]["source_scores"] = {"vector": r["score"]}

        # Other signals: fill in or add as backfill
        for result_set, source_type in [
            (filename_results, "filename"),
            (metadata_results, "metadata"),
            (keyword_results, "keyword"),
        ]:
            for r in result_set:
                cid = r["id"]
                if cid not in candidates:
                    candidates[cid] = r
                    candidates[cid]["sources"] = {source_type: True}
                    candidates[cid]["source_scores"] = {source_type: r["score"]}
                else:
                    candidates[cid]["sources"][source_type] = True
                    candidates[cid]["source_scores"][source_type] = r["score"]

        return list(candidates.values())

    def _process_candidates(
        self,
        candidates: list[dict[str, Any]],
        count: int,
        similarity_threshold: float = 0.0,
        tags: list[str] | None = None,
        original_query: str | None = None,
        query_vector: list[float] | None = None,
    ) -> list[dict[str, Any]]:
        """Backend-agnostic post-processing pipeline.

        Steps (in order):
          1. score   — max-signal-wins with 0.1 agreement boost per extra source
          2. tag filter (optional)
          3. threshold filter on final score (redundant but safe)
          4. exact-match boost (when original_query provided)
          4b. rank weight — the chunk's own `rank_weight` metadata, if any
          4c. retrieval aliases — a chunk marked `retrieval_alias` gives its
              place to its document's best chunk
          5. content dedup — collapse near-identical chunks, keep highest scorer
          6. document diversity — decay 2nd/3rd/4th+ chunks of one document
          7. match-type diversity — 40/40/20 hybrid/vector-only/keyword-only
          8. truncate to `count`
        """
        # 1. score
        # The vector floor has to be computed across the whole candidate pool,
        # not per candidate: a result the vector search never returned is only
        # meaningfully "below the semantic hits" relative to the weakest one
        # present in this result set. See _calculate_combined_score.
        # The ceiling is the BEST vector score, not the worst. Vector search
        # returns `count` rows, so the worst one IS the count-th best cosine:
        # a floor built from it moves when the caller changes `count`, and the
        # same candidate would score differently for a query asking for 5
        # results than for one asking for 40. That is the count-dependence that
        # cost two sessions an afternoon in a different guise, and it does not
        # belong in scoring. The best score is stable however many rows come
        # back. It also keeps the rule proportionate: a keyword-only hit on an
        # exact error code or function name that the embedding missed lands
        # below the top answer without being buried under every weak vector hit.
        vector_ceiling = max(
            (c["vector_score"] for c in candidates if "vector_score" in c),
            default=None,
        )
        final_results = []
        for candidate in candidates:
            candidate["final_score"] = self._calculate_combined_score(
                candidate, similarity_threshold, vector_ceiling
            )
            final_results.append(candidate)
        final_results.sort(key=lambda x: x["final_score"], reverse=True)

        # 2. tag filter
        if tags:
            final_results = [
                r
                for r in final_results
                if any(tag in r["metadata"].get("tags", []) for tag in tags)
            ]

        # 3. threshold on final score (defense in depth)
        if similarity_threshold > 0:
            final_results = [
                r
                for r in final_results
                if r.get("final_score", 0) >= similarity_threshold
            ]

        # 4. exact-match boost
        if original_query:
            final_results = self._boost_exact_matches(final_results, original_query)
            # The boosts multiply -- x2.0 for an exact phrase, x1.5 twice more --
            # and they are applied after scoring, so a candidate the vector search
            # never returned could be scaled into the band below the semantic hits
            # and then multiplied straight back over them. Re-apply the ceiling
            # here so the invariant holds through the whole pipeline rather than
            # only until a boost fires. Candidates the vector search DID return
            # keep their boost: an exact phrase in the content is evidence about
            # the content, which is the kind of signal that is allowed to win.
            if vector_ceiling is not None:
                for r in final_results:
                    if "vector_score" not in r:
                        r["final_score"] = min(r["final_score"], vector_ceiling * 0.99)
            final_results.sort(key=lambda x: x["final_score"], reverse=True)

        # 4b. rank weight -- see _rank_weight
        weighted = False
        for r in final_results:
            score = r["final_score"]
            r["final_score"] = self._apply_rank_weight(score, r.get("metadata"))
            weighted = weighted or r["final_score"] != score
        if weighted:
            final_results.sort(key=lambda x: x["final_score"], reverse=True)

        # 4c. retrieval aliases -- see _resolve_retrieval_aliases
        final_results = self._resolve_retrieval_aliases(
            final_results, query_vector, tags, similarity_threshold, vector_ceiling
        )

        # 5. content dedup (sorted best-first, so the kept copy is the winner)
        final_results = self._dedupe_by_content(final_results)

        # 6/7. Diversity, applied over a FIXED window rather than `count`.
        #
        # Both stages reshape the head of the list relative to the number of
        # slots they are given: the filename penalty swaps entries around
        # inside the first target_count, and match-type diversity fills 40/40/20
        # quotas OF target_count. Passing `count` therefore made `count` an
        # input to the ranking rather than a limit on it — the caller asking
        # for 3 results and the caller asking for 5 got different documents
        # first, with different scores.
        #
        # Diversifying a fixed window and then truncating keeps the intent
        # (no single file or match type dominates what we hand back) while
        # making the ranking stable, so `score` means the same thing however
        # many results were requested.
        window = max(count, DIVERSITY_WINDOW)
        final_results = self._apply_diversity_penalties(final_results, window)
        final_results = self._apply_match_type_diversity(final_results, window)

        # Expose final_score as score for callers. Without this the CLI/skill
        # layer sees whatever per-source raw score the candidate was last tagged
        # with (from vector_search / keyword_search / etc) instead of the
        # combined, boosted, penalized final value — which misorders output.
        # pgvector's legacy path has done this for a long time; unify here.
        for r in final_results:
            r["score"] = r.get("final_score", r.get("score", 0.0))

        return final_results[:count]

    def _keyword_search_only(
        self,
        enhanced_text: str,
        count: int,
        tags: list[str] | None = None,
        original_query: str | None = None,
    ) -> list[dict[str, Any]]:
        """Fallback to keyword search only when vector search is unavailable"""
        keyword_results = self._keyword_search(enhanced_text, count, original_query)

        if tags:
            keyword_results = self._filter_by_tags(keyword_results, tags)

        return keyword_results[:count]

    # Embeddings scored per batch. Each batch is one matrix product, and only the
    # best `count` so far are kept between batches, so memory stays bounded by the
    # batch, not the index.
    VECTOR_BATCH = 4096

    def _vector_search(
        self, query_vector: NDArray | Any, count: int
    ) -> list[dict[str, Any]]:
        """The `count` chunks most similar to `query_vector` (cosine), best first.

        Every chunk with an embedding is scored. This used to read the first
        10,000 rows (``LIMIT 10000`` with no ORDER BY), so in a larger index the
        chunks after them were never compared at all and could not be found by
        meaning however close they were: no error, just missing results.
        """
        if not np or not cosine_similarity:
            return []
        if count <= 0:
            return []

        conn = None
        try:
            q = np.asarray(query_vector, dtype=np.float32).reshape(-1)
            q_norm = float(np.linalg.norm(q))
            if q_norm == 0.0:
                return []
            q = q / q_norm
            dims = q.shape[0]
            expected_bytes = dims * 4

            conn = sqlite3.connect(self.index_path)
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id, embedding
                FROM chunks
                WHERE embedding IS NOT NULL AND embedding != ''
            """)

            best_ids: NDArray | Any = np.empty(0, dtype=np.int64)
            best_scores: NDArray | Any = np.empty(0, dtype=np.float32)
            while True:
                rows = cursor.fetchmany(self.VECTOR_BATCH)
                if not rows:
                    break
                ids = []
                blobs = []
                for chunk_id, blob in rows:
                    if not blob or len(blob) != expected_bytes:
                        logger.warning(
                            f"Skipping chunk {chunk_id}: its embedding has "
                            f"{len(blob or b'') // 4} dimensions, the query has {dims}"
                        )
                        continue
                    ids.append(chunk_id)
                    blobs.append(blob)
                if not ids:
                    continue
                matrix = np.frombuffer(b"".join(blobs), dtype=np.float32).reshape(
                    len(ids), dims
                )
                norms = np.linalg.norm(matrix, axis=1)
                norms[norms == 0] = 1.0  # a zero vector scores 0, not NaN
                scores = (matrix @ q) / norms
                best_ids = np.concatenate([best_ids, np.asarray(ids, dtype=np.int64)])
                best_scores = np.concatenate([best_scores, scores.astype(np.float32)])
                if len(best_scores) > count:
                    keep = np.argpartition(-best_scores, count - 1)[:count]
                    best_ids, best_scores = best_ids[keep], best_scores[keep]

            order = np.argsort(-best_scores, kind="stable")
            top = [(int(best_ids[k]), float(best_scores[k])) for k in order]
            if not top:
                return []

            cursor.execute(
                "SELECT id, content, filename, section, tags, metadata FROM chunks "
                "WHERE id IN (SELECT value FROM json_each(?))",
                (json.dumps([chunk_id for chunk_id, _ in top]),),
            )
            rows_by_id = {row[0]: row for row in cursor.fetchall()}

            results = []
            for chunk_id, score in top:
                row = rows_by_id.get(chunk_id)
                if row is None:
                    continue
                _, content, filename, section, tags_json, metadata_json = row
                results.append(
                    {
                        "id": chunk_id,
                        "content": content,
                        "score": score,
                        "metadata": {
                            "filename": filename,
                            "section": section,
                            "tags": json.loads(tags_json) if tags_json else [],
                            "metadata": json.loads(metadata_json)
                            if metadata_json
                            else {},
                        },
                        "search_type": "vector",
                    }
                )
            return results

        except Exception as e:
            logger.error(f"Error in vector search: {e}")
            return []
        finally:
            if conn:
                conn.close()

    def _keyword_search(
        self, enhanced_text: str, count: int, original_query: str | None = None
    ) -> list[dict[str, Any]]:
        """Perform full-text search"""
        conn = None
        try:
            conn = sqlite3.connect(self.index_path)
            cursor = conn.cursor()

            # Escape FTS5 special characters
            escaped_text = self._escape_fts_query(enhanced_text)

            # FTS5 search
            cursor.execute(
                """
                SELECT c.id, c.content, c.filename, c.section, c.tags, c.metadata,
                       chunks_fts.rank
                FROM chunks_fts
                JOIN chunks c ON chunks_fts.rowid = c.id
                WHERE chunks_fts MATCH ?
                ORDER BY chunks_fts.rank
                LIMIT ?
            """,
                (escaped_text, count),
            )

            results = []
            for row in cursor.fetchall():
                chunk_id, content, filename, section, tags_json, metadata_json, rank = (
                    row
                )

                # Convert FTS rank to similarity score (higher rank = lower score)
                # FTS5 rank is negative, so we convert it to a positive similarity score
                score = 1.0 / (1.0 + abs(rank))

                results.append(
                    {
                        "id": chunk_id,
                        "content": content,
                        "score": float(score),
                        "metadata": {
                            "filename": filename,
                            "section": section,
                            "tags": json.loads(tags_json) if tags_json else [],
                            "metadata": json.loads(metadata_json)
                            if metadata_json
                            else {},
                        },
                        "search_type": "keyword",
                    }
                )

            # If FTS returns no results, try fallback LIKE search
            if not results:
                logger.debug(
                    f"FTS returned no results for '{enhanced_text}', trying fallback search"
                )
                return self._fallback_search(enhanced_text, count)

            return results

        except Exception as e:
            logger.error(f"Error in keyword search: {e}")
            # Fallback to simple LIKE search
            return self._fallback_search(enhanced_text, count)
        finally:
            if conn:
                conn.close()

    def _escape_fts_query(self, query: str) -> str:
        """Escape special characters for FTS5 queries"""
        # FTS5 uses double quotes to escape terms with special characters
        # Remove characters that can't be quoted, then wrap each term in double quotes
        # First remove any existing double quotes from the query
        cleaned = query.replace('"', "")
        # Split into terms and quote each one to neutralize special chars
        terms = cleaned.split()
        escaped_terms = [f'"{term}"' for term in terms if term]
        return " ".join(escaped_terms)

    def _fallback_search(self, enhanced_text: str, count: int) -> list[dict[str, Any]]:
        """Fallback search using LIKE when FTS fails"""
        conn = None
        try:
            conn = sqlite3.connect(self.index_path)
            cursor = conn.cursor()

            # Simple LIKE search with word boundaries
            search_terms = enhanced_text.lower().split()
            like_conditions = []
            params: list[Any] = []

            for term in search_terms[
                :5
            ]:  # Limit to 5 terms to avoid too complex queries
                # Search for term with word boundaries (space or punctuation)
                like_conditions.append("""
                    (LOWER(processed_content) LIKE ? 
                     OR LOWER(processed_content) LIKE ? 
                     OR LOWER(processed_content) LIKE ?
                     OR LOWER(processed_content) LIKE ?)
                """)
                params.extend(
                    [
                        f"% {term} %",  # space on both sides
                        f"{term} %",  # at beginning
                        f"% {term}",  # at end
                        f"{term}",  # exact match
                    ]
                )

            if not like_conditions:
                return []

            # Also search in original content
            content_conditions = []
            for term in search_terms[:5]:
                content_conditions.append("""
                    (LOWER(content) LIKE ? 
                     OR LOWER(content) LIKE ? 
                     OR LOWER(content) LIKE ?
                     OR LOWER(content) LIKE ?)
                """)
                params.extend(
                    [
                        f"% {term} %",  # with spaces
                        f"{term} %",  # at beginning
                        f"% {term}",  # at end
                        f"{term}",  # exact match
                    ]
                )

            query = f"""
                SELECT id, content, filename, section, tags, metadata
                FROM chunks
                WHERE ({" OR ".join(like_conditions)})
                   OR ({" OR ".join(content_conditions)})
                LIMIT ?
            """  # noqa: S608  # interpolated parts are internal static SQL fragments ("col LIKE ?"); all user terms bind via ? params
            params.append(count)

            cursor.execute(query, params)

            results = []
            for row in cursor.fetchall():
                chunk_id, content, filename, section, tags_json, metadata_json = row

                # Simple scoring based on term matches with word boundaries
                content_lower = content.lower()
                # Check for whole word matches
                word_matches = 0
                for term in search_terms:
                    term_lower = term.lower()
                    # Check word boundaries
                    if (
                        f" {term_lower} " in f" {content_lower} "
                        or content_lower.startswith(f"{term_lower} ")
                        or content_lower.endswith(f" {term_lower}")
                        or content_lower == term_lower
                    ):
                        word_matches += 1
                score = word_matches / len(search_terms) if search_terms else 0.0

                results.append(
                    {
                        "id": chunk_id,
                        "content": content,
                        "score": float(score),
                        "metadata": {
                            "filename": filename,
                            "section": section,
                            "tags": json.loads(tags_json) if tags_json else [],
                            "metadata": json.loads(metadata_json)
                            if metadata_json
                            else {},
                        },
                        "search_type": "fallback",
                    }
                )

            # Sort by score
            results.sort(key=lambda x: x["score"], reverse=True)

            return results

        except Exception as e:
            logger.error(f"Error in fallback search: {e}")
            return []
        finally:
            if conn:
                conn.close()

    def _merge_results(
        self,
        vector_results: list[dict[str, Any]],
        keyword_results: list[dict[str, Any]],
        vector_weight: float | None = None,
        keyword_weight: float | None = None,
    ) -> list[dict[str, Any]]:
        """Merge and rank vector and keyword search results"""
        # Use provided weights or defaults
        if vector_weight is None:
            vector_weight = 0.7
        if keyword_weight is None:
            keyword_weight = 0.3

        # Create a combined list with weighted scores
        combined = {}

        # Add vector results with weight
        for result in vector_results:
            chunk_id = result["id"]
            combined[chunk_id] = result.copy()
            combined[chunk_id]["vector_score"] = result["score"]
            combined[chunk_id]["keyword_score"] = 0.0

        # Add keyword results with weight
        for result in keyword_results:
            chunk_id = result["id"]
            if chunk_id in combined:
                combined[chunk_id]["keyword_score"] = result["score"]
            else:
                combined[chunk_id] = result.copy()
                combined[chunk_id]["vector_score"] = 0.0
                combined[chunk_id]["keyword_score"] = result["score"]

        # Calculate combined score (weighted average)

        for result in combined.values():
            vector_score = result.get("vector_score", 0.0)
            keyword_score = result.get("keyword_score", 0.0)
            result["score"] = (
                vector_score * vector_weight + keyword_score * keyword_weight
            )

            # Add debug info
            result["metadata"]["search_scores"] = {
                "vector": vector_score,
                "keyword": keyword_score,
                "combined": result["score"],
            }

        # Sort by combined score
        return sorted(combined.values(), key=lambda x: x["score"], reverse=True)

    def _filter_by_tags(
        self, results: list[dict[str, Any]], required_tags: list[str]
    ) -> list[dict[str, Any]]:
        """Filter results by required tags"""
        filtered = []
        for result in results:
            result_tags = result["metadata"].get("tags", [])
            if any(tag in result_tags for tag in required_tags):
                filtered.append(result)
        return filtered

    def _boost_exact_matches(
        self, results: list[dict[str, Any]], original_query: str
    ) -> list[dict[str, Any]]:
        """Boost scores for results that contain exact matches of the original query"""
        if not original_query:
            return results

        # Extract key phrases to look for
        query_lower = original_query.lower()

        for result in results:
            content_lower = result["content"].lower()
            filename_lower = result["metadata"].get("filename", "").lower()

            # Boost for exact phrase match in content
            if query_lower in content_lower:
                result["score"] *= 2.0  # Double score for exact match
                result["final_score"] = result.get("final_score", result["score"]) * 2.0

            # Boost for matches in filenames that suggest relevance
            if any(
                term in filename_lower
                for term in ["example", "sample", "demo", "tutorial", "guide"]
            ) and (
                "example" in query_lower
                or "sample" in query_lower
                or "code" in query_lower
            ):
                result["score"] *= 1.5
                result["final_score"] = result.get("final_score", result["score"]) * 1.5

            # Boost for "getting started" type queries
            if "getting started" in query_lower and "start" in content_lower:
                result["score"] *= 1.5
                result["final_score"] = result.get("final_score", result["score"]) * 1.5

        return results

    @staticmethod
    def _escape_like(value: str) -> str:
        """Escape LIKE wildcard characters in user input"""
        return value.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")

    def _filename_search(self, query: str, count: int) -> list[dict[str, Any]]:
        """Search for query in filenames with term coverage scoring"""
        conn = None
        try:
            conn = sqlite3.connect(self.index_path)
            cursor = conn.cursor()

            query_lower = query.lower()
            terms = query_lower.split()

            # First try exact phrase match (escape LIKE wildcards in user input)
            escaped_query = self._escape_like(query_lower)
            cursor.execute(
                """
                SELECT DISTINCT id, content, filename, section, tags, metadata
                FROM chunks
                WHERE LOWER(filename) LIKE ? ESCAPE '\\'
                LIMIT ?
            """,
                (f"%{escaped_query}%", count),
            )

            results = []
            seen_ids = set()

            # Process exact matches
            for row in cursor.fetchall():
                chunk_id, content, filename, section, tags_json, metadata_json = row
                seen_ids.add(chunk_id)

                # High score for exact phrase match
                filename_lower = filename.lower()
                basename = (
                    filename_lower.split("/")[-1]
                    if "/" in filename_lower
                    else filename_lower
                )
                # Exact match in basename gets increased weight over a path match
                score = 3.0 if query_lower in basename else 2.0

                results.append(
                    {
                        "id": chunk_id,
                        "content": content,
                        "score": float(score),
                        "metadata": {
                            "filename": filename,
                            "section": section,
                            "tags": json.loads(tags_json) if tags_json else [],
                            "metadata": json.loads(metadata_json)
                            if metadata_json
                            else {},
                        },
                        "search_type": "filename",
                        "match_coverage": 1.0,  # Exact match = 100% coverage
                    }
                )

            # Then search for files containing ANY of the terms
            if terms and len(results) < count * 3:  # Get more candidates
                # Build OR query for any term match (escape LIKE wildcards)
                conditions = []
                params: list[Any] = []
                for term in terms:
                    conditions.append("LOWER(filename) LIKE ? ESCAPE '\\'")
                    params.append(f"%{self._escape_like(term)}%")

                sql = f"""
                    SELECT DISTINCT id, content, filename, section, tags, metadata
                    FROM chunks
                    WHERE ({" OR ".join(conditions)})
                    AND id NOT IN ({",".join(["?" for _ in seen_ids]) if seen_ids else "0"})
                    LIMIT ?
                """  # noqa: S608  # interpolated parts are internal static fragments + "?" placeholders; all user/seen-id values bind via ? params
                if seen_ids:
                    params.extend(seen_ids)
                params.append(count * 3)

                cursor.execute(sql, params)

                for row in cursor.fetchall():
                    chunk_id, content, filename, section, tags_json, metadata_json = row

                    # Enhanced scoring based on term coverage
                    filename_lower = filename.lower()
                    basename = (
                        filename_lower.split("/")[-1]
                        if "/" in filename_lower
                        else filename_lower
                    )

                    # Count matches in basename vs full path
                    basename_matches = sum(1 for term in terms if term in basename)
                    path_matches = sum(1 for term in terms if term in filename_lower)

                    # Calculate term coverage (what % of query terms are matched)
                    term_coverage = path_matches / len(terms) if terms else 0
                    basename_coverage = basename_matches / len(terms) if terms else 0

                    # Check for substring bonus (e.g., "code_examples" contains both terms together)
                    substring_bonus = 0.0
                    if len(terms) > 1:
                        # Check if terms appear consecutively
                        for i in range(len(terms) - 1):
                            if (
                                f"{terms[i]}_{terms[i + 1]}" in filename_lower
                                or f"{terms[i]}{terms[i + 1]}" in filename_lower
                            ):
                                substring_bonus = 0.3
                                break

                    # Score based on coverage with exponential boost for more matches
                    if basename_coverage > 0:
                        # Exponential scoring for basename matches
                        score = basename_coverage**1.5 + substring_bonus
                    else:
                        # Lower score for path-only matches
                        score = (term_coverage * 0.5) ** 1.5 + substring_bonus

                    results.append(
                        {
                            "id": chunk_id,
                            "content": content,
                            "score": float(score),
                            "metadata": {
                                "filename": filename,
                                "section": section,
                                "tags": json.loads(tags_json) if tags_json else [],
                                "metadata": json.loads(metadata_json)
                                if metadata_json
                                else {},
                            },
                            "search_type": "filename",
                            "match_coverage": term_coverage,
                        }
                    )

            # Sort by score and return top results
            results.sort(key=lambda x: x["score"], reverse=True)
            return results[:count]

        except Exception as e:
            logger.error(f"Error in filename search: {e}")
            return []
        finally:
            if conn:
                conn.close()

    def _metadata_search(self, query: str, count: int) -> list[dict[str, Any]]:
        """Search in all metadata fields (tags, sections, category, product, source)"""
        conn = None
        try:
            conn = sqlite3.connect(self.index_path)
            cursor = conn.cursor()

            query_lower = query.lower()
            terms = query_lower.split()
            results = []
            seen_ids = set()

            # First, try to use the metadata_text column if it exists
            try:
                # Check if metadata_text column exists
                cursor.execute("PRAGMA table_info(chunks)")
                columns = [col[1] for col in cursor.fetchall()]
                has_metadata_text = "metadata_text" in columns
            except Exception:
                has_metadata_text = False

            if has_metadata_text:
                # Use the new metadata_text column for efficient searching
                # Build conditions for each term (escape LIKE wildcards)
                conditions = []
                params: list[Any] = []
                for term in terms:
                    conditions.append("metadata_text LIKE ? ESCAPE '\\'")
                    params.append(f"%{self._escape_like(term)}%")

                if conditions:
                    query_sql = f"""
                        SELECT id, content, filename, section, tags, metadata
                        FROM chunks
                        WHERE {" AND ".join(conditions)}
                        LIMIT ?
                    """  # noqa: S608  # interpolated conditions are internal static "metadata_text LIKE ?" fragments; user terms bind via ? params
                    params.append(count * 10)
                    cursor.execute(query_sql, params)

                    for row in cursor.fetchall():
                        (
                            chunk_id,
                            content,
                            filename,
                            section,
                            tags_json,
                            metadata_json,
                        ) = row

                        if chunk_id in seen_ids:
                            continue

                        # Parse metadata
                        metadata = json.loads(metadata_json) if metadata_json else {}
                        tags = json.loads(tags_json) if tags_json else []

                        # Calculate score based on how many terms match
                        score = 0.0
                        for term in terms:
                            # Check metadata values
                            metadata_str = json.dumps(metadata).lower()
                            if term in metadata_str:
                                score += 1.5
                            # Check tags
                            if any(term in str(tag).lower() for tag in tags):
                                score += 1.0
                            # Check section
                            if section and term in section.lower():
                                score += 0.8

                        if score > 0:
                            seen_ids.add(chunk_id)
                            results.append(
                                {
                                    "id": chunk_id,
                                    "content": content,
                                    "score": score,
                                    "metadata": {
                                        "filename": filename,
                                        "section": section,
                                        "tags": tags,
                                        "metadata": metadata,
                                    },
                                    "search_type": "metadata",
                                }
                            )

            # Fallback: search for JSON metadata embedded in content
            # This ensures backwards compatibility
            if len(results) < count:
                # Build specific conditions for known patterns
                specific_conditions = []
                specific_params: list[Any] = []

                # Look for specific high-value patterns first
                if "code" in terms and "examples" in terms:
                    specific_conditions.append(
                        'content LIKE \'%"category": "Code Examples"%\''
                    )
                if "sdk" in terms:
                    specific_conditions.append(
                        "content LIKE '%\"product\": \"%' || 'SDK' || '%\"%'"
                    )

                # General term search in JSON content
                for term in terms:
                    specific_conditions.append("content LIKE ?")
                    specific_params.append(f'%"{term}%')

                if specific_conditions:
                    # Limit conditions to avoid too broad search
                    conditions_to_use = specific_conditions[:10]
                    params_to_use = specific_params[:10]
                    # Use parameterized query for seen_ids to prevent SQL injection
                    if seen_ids:
                        seen_placeholders = ",".join(["?" for _ in seen_ids])
                        not_in_clause = f"AND id NOT IN ({seen_placeholders})"
                        params_to_use.extend(list(seen_ids))
                    else:
                        not_in_clause = "AND id NOT IN (0)"
                    query_sql = f"""
                        SELECT id, content, filename, section, tags, metadata
                        FROM chunks
                        WHERE ({" OR ".join(conditions_to_use)})
                        {not_in_clause}
                        LIMIT ?
                    """  # noqa: S608  # interpolated parts are internal static fragments + "?" placeholders (not_in_clause); all values bind via ? params
                    params_to_use.append(count * 5)
                    cursor.execute(query_sql, params_to_use)

                    rows = cursor.fetchall()
                else:
                    rows = []

                for row in rows:
                    chunk_id, content, filename, section, tags_json, metadata_json = row

                    if chunk_id in seen_ids:
                        continue

                    # Try to extract metadata from JSON content
                    json_metadata = {}
                    try:
                        # Look for metadata in JSON structure
                        if '"metadata":' in content:
                            # More robust regex to extract nested JSON object
                            # This handles nested braces properly
                            start = content.find('"metadata":')
                            if start != -1:
                                # Find the opening brace
                                brace_start = content.find("{", start)
                                if brace_start != -1:
                                    # Count braces to find matching closing brace
                                    brace_count = 0
                                    i = brace_start
                                    while i < len(content):
                                        if content[i] == "{":
                                            brace_count += 1
                                        elif content[i] == "}":
                                            brace_count -= 1
                                            if brace_count == 0:
                                                # Found matching closing brace
                                                metadata_str = content[
                                                    brace_start : i + 1
                                                ]
                                                json_metadata = json.loads(metadata_str)
                                                break
                                        i += 1
                    except Exception:  # noqa: S110  # best-effort optional metadata JSON parse; scoring continues without it
                        pass

                    # Calculate score based on matches
                    score = 0.0
                    fields_matched = 0

                    # Check JSON metadata extracted from content
                    if json_metadata:
                        # Check category - count how many terms match
                        category = json_metadata.get("category", "").lower()
                        if category:
                            category_matches = sum(
                                1 for term in terms if term in category
                            )
                            if category_matches > 0:
                                score += 1.8 * (
                                    category_matches / len(terms) if terms else 1
                                )
                                fields_matched += 1

                        # Check product - count how many terms match
                        product = json_metadata.get("product", "").lower()
                        if product:
                            product_matches = sum(
                                1 for term in terms if term in product
                            )
                            if product_matches > 0:
                                score += 1.5 * (
                                    product_matches / len(terms) if terms else 1
                                )
                                fields_matched += 1

                        # Check source
                        source = json_metadata.get("source", "").lower()
                        if source:
                            source_matches = sum(1 for term in terms if term in source)
                            if source_matches > 0:
                                score += 1.2 * (
                                    source_matches / len(terms) if terms else 1
                                )
                                fields_matched += 1

                    # Also check tags from JSON metadata
                    json_tags = json_metadata.get("tags", [])
                    if json_tags:
                        tags_str = str(json_tags).lower()
                        tag_matches: float = sum(
                            1 for term in terms if term in tags_str
                        )
                        if tag_matches > 0:
                            score += 1.3 * (tag_matches / len(terms) if terms else 1)
                            fields_matched += 1

                    if score > 0:
                        seen_ids.add(chunk_id)
                        results.append(
                            {
                                "id": chunk_id,
                                "content": content,
                                "score": float(score),
                                "metadata": {
                                    "filename": filename,
                                    "section": section,
                                    "tags": json.loads(tags_json) if tags_json else [],
                                    "metadata": json.loads(metadata_json)
                                    if metadata_json
                                    else {},
                                },
                                "search_type": "metadata",
                                "fields_matched": fields_matched,
                            }
                        )
                        logger.debug(
                            f"Metadata match: {filename} - score={score:.2f}, fields_matched={fields_matched}, json_metadata={json_metadata}"
                        )

            # Also get chunks with regular metadata
            cursor.execute(
                """
                SELECT id, content, filename, section, tags, metadata
                FROM chunks
                WHERE (tags IS NOT NULL AND tags != '') 
                   OR (metadata IS NOT NULL AND metadata != '{}')
                   OR (section IS NOT NULL AND section != '')
                LIMIT ?
            """,
                (count * 10,),
            )  # Get more to search through

            for row in cursor.fetchall():
                chunk_id, content, filename, section, tags_json, metadata_json = row

                if chunk_id in seen_ids:
                    continue

                # Parse metadata
                tags = json.loads(tags_json) if tags_json else []
                metadata = json.loads(metadata_json) if metadata_json else {}

                # Flatten nested metadata if present
                if "metadata" in metadata:
                    # Handle double-nested metadata from some indexes
                    nested_meta = metadata["metadata"]
                    metadata.update(nested_meta)

                # Initialize scoring components
                score_components: dict[str, float] = {
                    "tags": 0,
                    "section": 0,
                    "category": 0,
                    "product": 0,
                    "source": 0,
                    "description": 0,
                }

                # Check tags
                if tags:
                    tag_matches = 0.0
                    for tag in tags:
                        tag_lower = tag.lower()
                        # Full query match in tag
                        if query_lower in tag_lower:
                            tag_matches += 2.0
                        else:
                            # Individual term matches
                            term_matches = sum(1 for term in terms if term in tag_lower)
                            tag_matches += term_matches * 0.5

                    if tag_matches > 0:
                        score_components["tags"] = min(1.0, tag_matches / len(tags))

                # Check section
                if section and section.lower() != "none":
                    section_lower = section.lower()
                    if query_lower in section_lower:
                        score_components["section"] = 1.0
                    else:
                        term_matches = sum(1 for term in terms if term in section_lower)
                        score_components["section"] = (
                            (term_matches / len(terms)) * 0.8 if terms else 0
                        )

                # Check category field
                category = metadata.get("category", "")
                if category:
                    category_lower = category.lower()
                    if query_lower in category_lower:
                        score_components["category"] = 1.0
                    else:
                        term_matches = sum(
                            1 for term in terms if term in category_lower
                        )
                        score_components["category"] = (
                            (term_matches / len(terms)) * 0.9 if terms else 0
                        )

                # Check product field
                product = metadata.get("product", "")
                if product:
                    product_lower = product.lower()
                    if query_lower in product_lower:
                        score_components["product"] = 1.0
                    else:
                        term_matches = sum(1 for term in terms if term in product_lower)
                        score_components["product"] = (
                            (term_matches / len(terms)) * 0.8 if terms else 0
                        )

                # Check source field (original filename)
                source = metadata.get("source", "")
                if source:
                    source_lower = source.lower()
                    if query_lower in source_lower:
                        score_components["source"] = 1.0
                    else:
                        term_matches = sum(1 for term in terms if term in source_lower)
                        score_components["source"] = (
                            (term_matches / len(terms)) * 0.7 if terms else 0
                        )

                # Check description or title fields
                description = metadata.get("description", metadata.get("title", ""))
                if description:
                    desc_lower = description.lower()
                    if query_lower in desc_lower:
                        score_components["description"] = 0.8
                    else:
                        term_matches = sum(1 for term in terms if term in desc_lower)
                        score_components["description"] = (
                            (term_matches / len(terms)) * 0.6 if terms else 0
                        )

                # Calculate total score with weights
                weights = {
                    "category": 1.8,  # Strong signal
                    "product": 1.5,  # Strong signal
                    "tags": 1.3,  # Good signal
                    "source": 1.2,  # Good signal
                    "section": 1.0,  # Moderate signal
                    "description": 0.8,  # Weaker signal
                }

                total_score = sum(
                    score_components[field] * weights.get(field, 1.0)
                    for field in score_components
                )

                # Track match coverage
                fields_matched = sum(
                    1 for score in score_components.values() if score > 0
                )
                match_coverage = (
                    sum(
                        1
                        for term in terms
                        if any(
                            term in str(field_value).lower()
                            for field_value in [
                                tags,
                                section,
                                category,
                                product,
                                source,
                                description,
                            ]
                            if field_value
                        )
                    )
                    / len(terms)
                    if terms
                    else 0
                )

                if total_score > 0:
                    results.append(
                        {
                            "id": chunk_id,
                            "content": content,
                            "score": float(total_score),
                            "metadata": {
                                "filename": filename,
                                "section": section,
                                "tags": tags,
                                "metadata": metadata,
                                "category": category,
                                "product": product,
                                "source": source,
                            },
                            "search_type": "metadata",
                            "metadata_matches": score_components,
                            "fields_matched": fields_matched,
                            "match_coverage": match_coverage,
                        }
                    )
                    seen_ids.add(chunk_id)

            # Sort by score and return top results
            results.sort(key=lambda x: x["score"], reverse=True)
            return results[:count]

        except Exception as e:
            logger.error(f"Error in metadata search: {e}")
            return []
        finally:
            if conn:
                conn.close()

    def _add_vector_scores_to_candidates(
        self,
        candidates: dict[str, dict[str, Any]],
        query_vector: NDArray,
        similarity_threshold: float,
    ) -> None:
        """Add vector similarity scores to existing candidates"""
        if not candidates or not np:
            return

        conn = None
        try:
            conn = sqlite3.connect(self.index_path)
            cursor = conn.cursor()

            # Get embeddings for candidate chunks only
            chunk_ids = list(candidates.keys())
            placeholders = ",".join(["?" for _ in chunk_ids])

            cursor.execute(
                f"""
                SELECT id, embedding
                FROM chunks
                WHERE id IN ({placeholders}) AND embedding IS NOT NULL AND embedding != ''
            """,  # noqa: S608  # {placeholders} is a generated "?,?,..." bind-placeholder string; chunk ids bind via ? params
                chunk_ids,
            )

            for row in cursor.fetchall():
                chunk_id, embedding_blob = row

                if not embedding_blob:
                    continue

                try:
                    # Convert embedding back to numpy array
                    embedding = np.frombuffer(embedding_blob, dtype=np.float32).reshape(
                        1, -1
                    )

                    # Calculate similarity
                    similarity = cosine_similarity(query_vector, embedding)[0][0]
                    distance = 1 - similarity

                    # Add vector scores to candidate
                    candidates[chunk_id]["vector_score"] = float(similarity)
                    candidates[chunk_id]["vector_distance"] = float(distance)
                    candidates[chunk_id]["sources"]["vector_rerank"] = True

                except Exception as e:
                    logger.debug(
                        f"Error processing embedding for chunk {chunk_id}: {e}"
                    )
                    continue

        except Exception as e:
            logger.error(f"Error in vector re-ranking: {e}")
        finally:
            if conn:
                conn.close()

    TIEBREAK_MAX = 0.05

    def _calculate_combined_score(
        self,
        candidate: dict[str, Any],
        similarity_threshold: float,
        vector_ceiling: float | None = None,
    ) -> float:
        """Score a candidate. Non-semantic signals reorder; they do not choose.

        This used to be max-signal-wins: the strongest of vector, keyword,
        filename or metadata became the base, plus 0.1 per agreeing source. The
        signals are not on the same scale, though. Cosine similarity is bounded
        by what the embedding model can express and tops out near 0.62 on a real
        corpus, while metadata term coverage maxes at 0.60 by construction and a
        basename hit is a flat 0.67 -- and all of them collect the same boost. A
        constant therefore outranks a similarity by design.

        Measured on "play audio to the caller": call-flow-builder/gather-input,
        whose best cosine for that query is 0.555, scored 0.800 and took rank 1
        over swml/reference/calling/play at 0.620. A page about GATHERING INPUT
        answered a question about PLAYING AUDIO, because term coverage saturated
        where the vector could not.

        Normalising the constants into the cosine range was the alternative and
        it is worse: that range moves with the corpus and the embedding model, so
        the calibration would rot silently and nothing would say so. This fails
        safe instead. A candidate the vector search actually found keeps its
        cosine and earns at most TIEBREAK_MAX from agreement -- enough to order
        near-ties, never enough to leapfrog a materially better match. A
        candidate the vector search never returned is mapped into the band below
        the best semantic hit: still reachable, still ordered among its peers,
        but unable to take the top from a page genuinely closer to the question.
        """
        agreement_boost = 0.1  # Boost per additional agreeing source

        # Collect all available scores. Typed dict[str, float] so the
        # max()/arithmetic below yields a concrete float (candidate[...] is Any).
        scores: dict[str, float] = {}
        if "vector_score" in candidate:
            scores["vector"] = candidate["vector_score"]

        source_scores = candidate.get("source_scores", {})
        for source_type, score in source_scores.items():
            if source_type not in scores:
                scores[source_type] = score

        if not scores:
            return 0.0

        if "vector" in scores:
            boost = agreement_boost * (len(scores) - 1)
            return min(1.0, scores["vector"] + min(self.TIEBREAK_MAX, boost))

        base = max(scores.values())
        if vector_ceiling is None:
            # Nothing semantic in the pool to rank against, so there is no
            # ceiling to enforce; keep the previous behaviour rather than
            # invent a floor out of nothing.
            boost = agreement_boost * (len(scores) - 1)
            return min(1.0, base + boost)
        # Scale into [0, vector_ceiling) so relative order survives but the
        # ceiling does not.
        return min(1.0, base * vector_ceiling * 0.99)

    def _dedupe_by_content(self, results: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """Collapse exact/near-exact content duplicates, keeping the highest-scoring copy.

        Index quality varies: some source docs contain repeated boilerplate (footers,
        disclaimers, "see also" blurbs) that get chunked into many near-identical
        entries. Without deduping, those repeated chunks can flood the top-N for any
        query whose surface words overlap, crowding out distinct content. This runs
        before diversity penalties and final ranking so downstream logic sees a clean
        pool.

        Content is normalized before hashing: lowercased, whitespace collapsed,
        leading/trailing punctuation stripped. This catches formatting variation.
        Results must already be sorted best-first so the kept copy is the winner.
        """
        import hashlib
        import re

        if not results:
            return results

        seen_hashes = {}
        deduped = []
        for result in results:
            content = result.get("content") or ""
            normalized = re.sub(r"\s+", " ", content.strip().lower())
            normalized = normalized.strip("*_`#>- \t\n")
            if not normalized:
                deduped.append(result)
                continue
            h = hashlib.sha1(
                normalized.encode("utf-8"), usedforsecurity=False
            ).hexdigest()
            if h in seen_hashes:
                continue
            seen_hashes[h] = True
            deduped.append(result)
        return deduped

    @staticmethod
    def _rank_weight(metadata: dict[str, Any] | None) -> float:
        """A chunk's declared rank weight: a number in (0, 1], else 1.0.

        Lets an index say some chunks are secondary sources -- commentary next
        to reference, say -- so that when both match, the reference wins,
        without the query having to say which kind it wants. It multiplies a
        positive final score and divides a negative one, so it only ever
        demotes: nothing can be weighted above
        what its relevance earned, which keeps the rule that non-semantic
        signals may reorder results but not choose them. Values outside
        (0, 1], booleans and non-numbers are ignored rather than trusted.
        """
        w = _chunk_metadata(metadata).get("rank_weight")
        if isinstance(w, bool) or not isinstance(w, (int, float)):
            return 1.0
        return float(w) if 0.0 < w <= 1.0 else 1.0

    @classmethod
    def _apply_rank_weight(cls, score: float, metadata: dict[str, Any] | None) -> float:
        """A score with the chunk's rank weight applied.

        Moves the score down either way: a negative score (a vector match
        below 0, with no threshold) multiplied toward 0 would rise, so it's
        divided instead.
        """
        w = cls._rank_weight(metadata)
        if w == 1.0:
            return score
        return score * w if score >= 0 else score / w

    def _resolve_retrieval_aliases(
        self,
        results: list[dict[str, Any]],
        query_vector: list[float] | None,
        tags: list[str] | None,
        similarity_threshold: float,
        vector_ceiling: float | None,
    ) -> list[dict[str, Any]]:
        """Give each retrieval alias's place to its document's best chunk.

        A chunk marked ``retrieval_alias: true`` is written to be matched, not
        read: the words people use for a page its own text never uses, say
        "register my business for 10DLC texting" for a page titled
        "Registration". As short chunks they match those queries far better
        than the page does, but their text answers nothing. So where one
        matches, the result is its document's best chunk for the query: the
        best-scoring candidate of that document that isn't an alias, else the
        chunk the backend finds most similar to the query. That chunk comes
        back as it is stored, content and metadata unchanged, with the alias's
        text added as ``metadata["matched_via"]``. Its score is the higher of
        its own and the alias's, with its own rank weight applied to both; the
        alias stands for the page, so the chunk needn't meet
        ``similarity_threshold`` itself. A chunk is returned once however many
        aliases resolve to it. An alias stays as it is when no other chunk of
        its document can be found that the query may return.

        ``results`` must be sorted best-first; the result is too.
        """
        if not any(_is_retrieval_alias(r.get("metadata")) for r in results):
            return results

        best: dict[str, dict[str, Any]] = {}
        wanted: set[str] = set()
        for r in results:
            key = _result_document(r)
            if key is None:
                continue
            if _is_retrieval_alias(r.get("metadata")):
                wanted.add(key)
            elif key not in best:
                best[key] = r

        missing = sorted(wanted - best.keys())
        if missing and query_vector is not None:
            for key, chunk in self._fetch_best_chunks(
                query_vector, missing, tags
            ).items():
                score = self._calculate_combined_score(
                    chunk, similarity_threshold, vector_ceiling
                )
                chunk["final_score"] = self._apply_rank_weight(
                    score, chunk.get("metadata")
                )
                best[key] = chunk

        resolved: list[dict[str, Any]] = []
        by_id: dict[Any, dict[str, Any]] = {}
        for r in results:
            target: dict[str, Any] | None = r
            if _is_retrieval_alias(r.get("metadata")):
                key = _result_document(r)
                target = best.get(key) if key is not None else None
            if target is None:
                resolved.append(r)
                continue
            chunk_id = target.get("id")
            if chunk_id is not None and chunk_id in by_id:
                # Sorted best-first, so the copy already placed scores at least this
                continue
            chunk = dict(target)
            if target is not r:
                chunk["metadata"] = dict(target.get("metadata") or {})
                chunk["metadata"]["matched_via"] = r.get("content")
                # The chunk's own rank weight applies to the score it inherits
                inherited = self._apply_rank_weight(
                    r["final_score"], target.get("metadata")
                )
                chunk["final_score"] = max(inherited, target["final_score"])
            if chunk_id is not None:
                by_id[chunk_id] = chunk
            resolved.append(chunk)

        resolved.sort(key=lambda x: x["final_score"], reverse=True)
        return resolved

    def _fetch_best_chunks(
        self, query_vector: list[float], documents: list[str], tags: list[str] | None
    ) -> dict[str, dict[str, Any]]:
        """Each document's chunk most similar to the query, skipping aliases.

        Asks the backend (fetch_best_chunks, or the sqlite index), then keeps
        only what the rules allow: a chunk of one of ``documents``, not an
        alias, carrying one of ``tags`` if any are given, the most similar per
        document. A backend that can't answer, or fails, leaves the aliases as
        they are rather than failing the search.
        """
        try:
            if self._backend is not None:
                fetch = getattr(self._backend, "fetch_best_chunks", None)
                if not callable(fetch):
                    return {}
                chunks = fetch(
                    query_vector=query_vector, documents=documents, tags=tags
                )
            elif self.backend == "sqlite":
                chunks = self._sqlite_best_chunks(query_vector, documents, tags)
            else:
                return {}
        except Exception as e:
            logger.warning(f"Retrieval aliases left unresolved: {e}")
            return {}

        wanted = set(documents)
        best: dict[str, dict[str, Any]] = {}
        for chunk in chunks or []:
            key = _result_document(chunk)
            if key not in wanted or _is_retrieval_alias(chunk.get("metadata")):
                continue
            score = chunk.get("vector_score")
            if not isinstance(score, (int, float)) or math.isnan(score):
                continue
            if tags and not any(
                tag in (chunk.get("metadata") or {}).get("tags", []) for tag in tags
            ):
                continue
            if key not in best or chunk["vector_score"] > best[key]["vector_score"]:
                best[key] = chunk
        return best

    def _sqlite_best_chunks(
        self, query_vector: list[float], documents: list[str], tags: list[str] | None
    ) -> list[dict[str, Any]]:
        """fetch_best_chunks for the sqlite index: every chunk of ``documents``
        is compared with the query, and the most similar of each is returned."""
        if not np or not documents:
            return []
        q = np.asarray(query_vector, dtype=np.float32).reshape(-1)
        q_norm = float(np.linalg.norm(q))
        if q_norm == 0.0:
            return []
        q = q / q_norm

        conn = sqlite3.connect(self.index_path)
        try:
            # Narrowed in SQL on every key document_key() reads, then checked
            # against document_key() itself by the caller.
            cursor = conn.execute(
                """
                SELECT id, content, filename, section, tags, metadata, embedding
                FROM chunks
                WHERE embedding IS NOT NULL AND embedding != ''
                  AND (filename IN (SELECT value FROM json_each(?1))
                       OR (json_valid(metadata) AND (
                           json_extract(metadata, '$.document') IN (SELECT value FROM json_each(?1))
                           OR json_extract(metadata, '$.url') IN (SELECT value FROM json_each(?1))
                           OR json_extract(metadata, '$.source') IN (SELECT value FROM json_each(?1)))))
                """,
                (json.dumps(documents),),
            )
            best: dict[str, dict[str, Any]] = {}
            for (
                chunk_id,
                content,
                filename,
                section,
                tags_json,
                metadata_json,
                blob,
            ) in cursor:
                if len(blob) != q.shape[0] * 4:
                    continue
                candidate = {
                    "id": chunk_id,
                    "content": content,
                    "metadata": {
                        "filename": filename,
                        "section": section,
                        "tags": json.loads(tags_json) if tags_json else [],
                        "metadata": json.loads(metadata_json) if metadata_json else {},
                    },
                    "search_type": "vector",
                }
                key = _result_document(candidate)
                if key is None or _is_retrieval_alias(candidate["metadata"]):
                    continue
                if tags and not any(
                    tag in candidate["metadata"]["tags"] for tag in tags
                ):
                    continue
                embedding = np.frombuffer(blob, dtype=np.float32)
                norm = float(np.linalg.norm(embedding)) or 1.0
                score = float(embedding @ q) / norm
                if key in best and best[key]["vector_score"] >= score:
                    continue
                candidate.update(
                    score=score,
                    vector_score=score,
                    vector_distance=1 - score,
                    sources={"vector": True},
                    source_scores={"vector": score},
                )
                best[key] = candidate
            return list(best.values())
        finally:
            conn.close()

    def _apply_diversity_penalties(
        self, results: list[dict[str, Any]], target_count: int
    ) -> list[dict[str, Any]]:
        """Apply penalties to prevent single-document dominance while maintaining quality.

        "Document" is document_key(): the chunk's `document`, `url` or `source`
        metadata before its `filename`. Keying on the file alone treated every
        chunk of a JSON collection as one document -- 50 separate rate cards in
        one pricing file decayed each other out of the results, and the
        per-minute card for "outbound call pricing" fell from 9th by relevance
        to below the top 20. For one-document-per-file indexes the key is the
        filename, as before.
        """
        if not results:
            return results

        # Track file occurrences
        file_counts: dict[str, int] = {}
        penalized_results = []

        # Define penalty multipliers
        occurrence_penalties = {
            1: 1.0,  # First chunk: no penalty
            2: 0.85,  # Second chunk: 15% penalty
            3: 0.7,  # Third chunk: 30% penalty
            4: 0.5,  # Fourth chunk: 50% penalty
        }

        for result in results:
            filename = _result_document(result)
            if filename is None:
                # No filename signal - skip penalty logic for this result
                penalized_result = result.copy()
                penalized_result["diversity_penalty"] = 1.0
                penalized_result["final_score"] = result.get(
                    "final_score", result.get("score", 0)
                )
                penalized_results.append(penalized_result)
                continue

            # Get current count for this file
            current_count = file_counts.get(filename, 0) + 1
            file_counts[filename] = current_count

            # Apply penalty based on occurrence
            penalty = occurrence_penalties.get(
                current_count, 0.4
            )  # 60% penalty for 5+ chunks

            # Create a copy to avoid modifying original
            penalized_result = result.copy()
            penalized_result["diversity_penalty"] = penalty
            penalized_result["final_score"] = (
                result.get("final_score", result.get("score", 0)) * penalty
            )

            penalized_results.append(penalized_result)

        # Re-sort by penalized scores
        penalized_results.sort(key=lambda x: x["final_score"], reverse=True)

        # Ensure minimum diversity if we have enough results
        if len(penalized_results) > target_count:
            unique_files = len(
                {_result_document(r) for r in penalized_results[:target_count]}
            )

            # If top results are too homogeneous (e.g., all from 1-2 files)
            if unique_files < min(3, target_count):
                # Try to inject some diversity
                selected = penalized_results[:target_count]
                rest = penalized_results[target_count:]
                seen_files = {_result_document(r) for r in selected}

                # Look for high-quality results from other files
                for j, result in enumerate(rest):
                    # Only inject a result from a new file that's reasonably good
                    # (within 50% of top score)
                    if (
                        _result_document(result) not in seen_files
                        and result["final_score"] > 0.5 * selected[0]["final_score"]
                    ):
                        # Replace the lowest scoring result from an over-represented file
                        for i in range(len(selected) - 1, -1, -1):
                            key = _result_document(selected[i])
                            if key is not None and file_counts.get(key, 0) > 2:
                                # Swapped, so the one it displaces isn't lost
                                # and the injected one isn't returned twice
                                rest[j] = selected[i]
                                selected[i] = result
                                seen_files.add(_result_document(result))
                                break

                penalized_results = selected + rest

        return penalized_results

    def _apply_match_type_diversity(
        self, results: list[dict[str, Any]], target_count: int
    ) -> list[dict[str, Any]]:
        """Ensure diversity of match types in final results

        Ensures we have a mix of:
        - Vector-only matches (semantic similarity, good for code examples)
        - Keyword-only matches (exact term matches)
        - Hybrid matches (both vector + keyword/metadata)
        """
        if not results or len(results) <= target_count:
            return results

        # Categorize results by match type
        vector_only = []
        keyword_only = []
        hybrid = []

        for result in results:
            sources = result.get("sources", {})
            has_vector = "vector" in sources
            has_keyword = any(k in sources for k in ["keyword", "filename", "metadata"])

            if has_vector and not has_keyword:
                vector_only.append(result)
            elif has_keyword and not has_vector:
                keyword_only.append(result)
            else:
                hybrid.append(result)

        # Build diverse result set
        # Target distribution: 40% hybrid, 40% vector-only, 20% keyword-only
        # This ensures we include semantic matches (code examples) even if keywords don't match
        diversified = []

        # Take top hybrid matches first (best overall)
        hybrid_target = max(1, int(target_count * 0.4))
        diversified.extend(hybrid[:hybrid_target])

        # Ensure we have vector-only matches (critical for code examples)
        vector_target = max(1, int(target_count * 0.4))
        diversified.extend(vector_only[:vector_target])

        # Add keyword-only matches
        keyword_target = max(1, int(target_count * 0.2))
        diversified.extend(keyword_only[:keyword_target])

        # Fill remaining slots with best remaining results regardless of type
        remaining_slots = target_count - len(diversified)
        if remaining_slots > 0:
            # Get all unused results
            used_ids = {r["id"] for r in diversified}
            unused = [r for r in results if r["id"] not in used_ids]
            diversified.extend(unused[:remaining_slots])

        # Sort by final score to maintain quality ordering
        diversified.sort(key=lambda x: x["final_score"], reverse=True)

        return diversified

    def get_stats(self) -> dict[str, Any]:
        """Get statistics about the search index"""
        # pgvector and backend objects report their own statistics
        if self._backend is not None:
            return self._backend.get_stats()

        # Original SQLite implementation
        conn = sqlite3.connect(self.index_path)
        cursor = conn.cursor()

        try:
            # Get total chunks
            cursor.execute("SELECT COUNT(*) FROM chunks")
            total_chunks = cursor.fetchone()[0]

            # Get total files
            cursor.execute("SELECT COUNT(DISTINCT filename) FROM chunks")
            total_files = cursor.fetchone()[0]

            # Get average chunk size
            cursor.execute("SELECT AVG(LENGTH(content)) FROM chunks")
            avg_chunk_size = cursor.fetchone()[0] or 0

            # Get file types
            cursor.execute("""
                SELECT 
                    CASE 
                        WHEN filename LIKE '%.md' THEN 'markdown'
                        WHEN filename LIKE '%.py' THEN 'python'
                        WHEN filename LIKE '%.txt' THEN 'text'
                        WHEN filename LIKE '%.pdf' THEN 'pdf'
                        WHEN filename LIKE '%.docx' THEN 'docx'
                        ELSE 'other'
                    END as file_type,
                    COUNT(DISTINCT filename) as count
                FROM chunks 
                GROUP BY file_type
            """)
            file_types = dict(cursor.fetchall())

            # Get languages
            cursor.execute("SELECT language, COUNT(*) FROM chunks GROUP BY language")
            languages = dict(cursor.fetchall())

            return {
                "total_chunks": total_chunks,
                "total_files": total_files,
                "avg_chunk_size": int(avg_chunk_size),
                "file_types": file_types,
                "languages": languages,
                "config": self.config,
            }

        finally:
            conn.close()
