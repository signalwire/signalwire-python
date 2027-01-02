"""
Copyright (c) 2025 SignalWire

This file is part of the SignalWire SDK.

Licensed under the MIT License.
See LICENSE file in the project root for full license information.
"""

# Retrieval aliases, and chunk metadata on the sqlite backend.
#
# A chunk marked retrieval_alias is written to be matched: the words people use
# for a page that the page itself never uses. It matches those queries better
# than the page does, but its text answers nothing, so search returns the
# page's best chunk in its place.

import json
import os
import tempfile
from pathlib import Path
from typing import Any

import pytest

from signalwire.search.search_engine import SearchEngine

np = pytest.importorskip("numpy")
pytest.importorskip("sklearn")

REG = "https://docs.example.com/messaging/10dlc/registration"
PRICING = "https://docs.example.com/messaging/pricing"


def _engine(backend: Any = None) -> SearchEngine:
    engine = SearchEngine.__new__(SearchEngine)
    engine._backend = backend
    engine.backend = "custom" if backend is not None else "sqlite"
    return engine


def _chunk(cid: Any, score: float, content: str, **metadata: Any) -> dict[str, Any]:
    return {
        "id": cid,
        "content": content,
        "final_score": score,
        "vector_score": score,
        "sources": {"vector": True},
        "source_scores": {"vector": score},
        "metadata": metadata,
    }


def _alias(cid: Any, score: float, content: str, document: str, **metadata: Any) -> dict[str, Any]:
    return _chunk(cid, score, content, document=document, retrieval_alias=True, **metadata)


class FakeBackend:
    def __init__(self, chunks: list[dict[str, Any]] | Exception) -> None:
        self.config: dict[str, Any] = {}
        self.chunks = chunks
        self.calls: list[dict[str, Any]] = []

    def fetch_candidates(self, **kwargs: Any) -> list[dict[str, Any]]:
        return []

    def get_stats(self) -> dict[str, Any]:
        return {}

    def fetch_best_chunks(self, **kwargs: Any) -> list[dict[str, Any]]:
        self.calls.append(kwargs)
        if isinstance(self.chunks, Exception):
            raise self.chunks
        return self.chunks


def _resolve(engine: SearchEngine, results: list[dict[str, Any]], tags: list[str] | None = None) -> list[dict[str, Any]]:
    results.sort(key=lambda r: r["final_score"], reverse=True)
    return engine._resolve_retrieval_aliases(results, [1.0, 0.0], tags, 0.0, None)


class TestResolveFromPool:
    def test_alias_gives_its_place_to_the_page_chunk_unchanged(self) -> None:
        page = _chunk(7, 0.45, "## Registration process\n1. Create a brand.", document=REG, filename="reg.md", chunk_index=3, section="Registration process")
        stub = _alias(90, 0.62, "Registration: register my business for 10DLC texting", REG, filename="use_cases.json", chunk_index=12)
        out = _resolve(_engine(), [stub, page])
        assert len(out) == 1
        (r,) = out
        assert r["id"] == 7
        assert r["content"] == "## Registration process\n1. Create a brand."
        assert r["metadata"]["filename"] == "reg.md"
        assert r["metadata"]["chunk_index"] == 3
        assert r["metadata"]["section"] == "Registration process"
        assert r["metadata"]["matched_via"] == "Registration: register my business for 10DLC texting"
        assert "retrieval_alias" not in r["metadata"]
        assert r["final_score"] == 0.62

    def test_the_pool_chunk_is_not_modified(self) -> None:
        page = _chunk(7, 0.45, "page", document=REG)
        _resolve(_engine(), [_alias(90, 0.62, "stub", REG), page])
        assert "matched_via" not in page["metadata"]
        assert page["final_score"] == 0.45

    def test_a_page_chunk_scoring_higher_keeps_its_own_score(self) -> None:
        out = _resolve(_engine(), [_alias(90, 0.40, "stub", REG), _chunk(7, 0.55, "page", document=REG)])
        assert [(r["id"], r["final_score"]) for r in out] == [(7, 0.55)]
        # It ranked on its own, so the alias didn't bring it back
        assert "matched_via" not in out[0]["metadata"]

    def test_the_chunks_rank_weight_applies_to_the_score_it_inherits(self) -> None:
        out = _resolve(_engine(), [
            _alias(90, 0.62, "stub", "commentary"),
            _chunk(5, 0.55, "reference", document="reference"),
            _chunk(7, 0.25, "commentary text", document="commentary", rank_weight=0.5),
        ])
        assert [(r["id"], r["final_score"]) for r in out] == [(5, 0.55), (7, 0.31)]

    def test_the_best_chunk_of_the_document_is_chosen(self) -> None:
        out = _resolve(_engine(), [
            _alias(90, 0.62, "stub", REG),
            _chunk(8, 0.30, "fees", document=REG),
            _chunk(7, 0.45, "process", document=REG),
        ])
        assert [r["id"] for r in out] == [7, 8]

    def test_several_aliases_for_one_page_return_it_once(self) -> None:
        out = _resolve(_engine(), [
            _alias(90, 0.62, "stub one", REG),
            _alias(91, 0.60, "stub two", REG),
            _alias(92, 0.58, "stub three", REG),
            _chunk(7, 0.45, "process", document=REG),
        ])
        assert [(r["id"], r["final_score"], r["metadata"]["matched_via"]) for r in out] == [(7, 0.62, "stub one")]

    def test_other_results_keep_their_order(self) -> None:
        out = _resolve(_engine(), [
            _alias(90, 0.62, "stub", REG),
            _chunk(5, 0.50, "rates", document=PRICING),
            _chunk(7, 0.45, "process", document=REG),
        ])
        assert [r["id"] for r in out] == [7, 5]

    def test_an_alias_for_a_page_with_no_other_chunk_stays(self) -> None:
        stub = _alias(90, 0.62, "stub", REG)
        out = _resolve(_engine(FakeBackend([])), [stub, _chunk(5, 0.5, "rates", document=PRICING)])
        assert [r["id"] for r in out] == [90, 5]
        assert out[0] is stub

    def test_no_aliases_is_a_no_op(self) -> None:
        results = [_chunk(5, 0.5, "a", document=PRICING), _chunk(6, 0.4, "b", document=REG)]
        assert _engine()._resolve_retrieval_aliases(results, None, None, 0.0, None) is results

    @pytest.mark.parametrize("flag", ["true", 1, "yes", None, False])
    def test_only_json_true_marks_an_alias(self, flag: Any) -> None:
        stub = _chunk(90, 0.62, "stub", document=REG, retrieval_alias=flag)
        out = _resolve(_engine(), [stub, _chunk(7, 0.45, "page", document=REG)])
        assert [r["id"] for r in out] == [90, 7]

    def test_an_alias_with_no_document_stays(self) -> None:
        stub = _chunk(90, 0.62, "stub", retrieval_alias=True)
        out = _resolve(_engine(), [stub, _chunk(7, 0.45, "page", document=REG)])
        assert [r["id"] for r in out] == [90, 7]

    def test_sqlite_nested_metadata(self) -> None:
        # The sqlite backend keeps the chunk's own metadata one level down
        stub = _chunk(90, 0.62, "stub", filename="use_cases.json", metadata={"document": REG, "retrieval_alias": True})
        page = _chunk(7, 0.45, "page", filename="reg.md", metadata={"document": REG, "chunk_index": 3})
        (r,) = _resolve(_engine(), [stub, page])
        assert r["id"] == 7
        assert r["metadata"]["filename"] == "reg.md"
        assert r["metadata"]["metadata"] == {"document": REG, "chunk_index": 3}
        assert r["metadata"]["matched_via"] == "stub"


class TestResolveFromBackend:
    def test_a_chunk_outside_the_pool_is_fetched(self) -> None:
        fetched = _chunk(7, 0.0, "## Registration process", document=REG, filename="reg.md", chunk_index=3)
        del fetched["final_score"]
        fetched["vector_score"] = 0.458
        backend = FakeBackend([fetched])
        out = _resolve(_engine(backend), [_alias(90, 0.62, "stub", REG), _chunk(5, 0.5, "rates", document=PRICING)])
        assert backend.calls == [{"query_vector": [1.0, 0.0], "documents": [REG], "tags": None}]
        assert [(r["id"], r["final_score"]) for r in out] == [(7, 0.62), (5, 0.5)]
        assert out[0]["content"] == "## Registration process"
        assert out[0]["metadata"]["matched_via"] == "stub"

    def test_the_backend_is_asked_only_for_documents_missing_from_the_pool(self) -> None:
        backend = FakeBackend([])
        _resolve(_engine(backend), [
            _alias(90, 0.62, "stub", REG),
            _alias(91, 0.61, "stub", PRICING),
            _chunk(5, 0.5, "rates", document=PRICING),
        ])
        assert [c["documents"] for c in backend.calls] == [[REG]]

    def test_what_the_backend_returns_is_checked(self) -> None:
        wrong_doc = _chunk(1, 0.0, "other", document=PRICING)
        another_alias = _alias(2, 0.0, "stub", REG)
        untagged = _chunk(3, 0.0, "untagged", document=REG, tags=["voice"])
        no_vector = {"id": 4, "content": "x", "metadata": {"document": REG, "tags": ["sms"]}}
        worse = _chunk(5, 0.0, "worse", document=REG, tags=["sms"])
        worse["vector_score"] = 0.2
        better = _chunk(6, 0.0, "better", document=REG, tags=["sms"])
        better["vector_score"] = 0.4
        backend = FakeBackend([wrong_doc, another_alias, untagged, no_vector, worse, better])
        out = _resolve(_engine(backend), [_alias(90, 0.62, "stub", REG, tags=["sms"])], tags=["sms"])
        assert [r["id"] for r in out] == [6]

    def test_a_fetched_chunk_keeps_its_rank_weight(self) -> None:
        fetched = _chunk(7, 0.0, "page", document=REG, rank_weight=0.5)
        fetched["vector_score"] = 0.8
        out = _resolve(_engine(FakeBackend([fetched])), [_alias(90, 0.30, "stub", REG)])
        assert [(r["id"], r["final_score"]) for r in out] == [(7, 0.4)]

    def test_a_nan_score_is_skipped(self) -> None:
        # pgvector gives NaN for a zero embedding; min(1.0, nan) would be 1.0
        zero = _chunk(7, 0.0, "zero embedding", document=REG)
        zero["vector_score"] = float("nan")
        real = _chunk(8, 0.0, "real", document=REG)
        real["vector_score"] = 0.3
        out = _resolve(_engine(FakeBackend([zero, real])), [_alias(90, 0.41, "stub", REG)])
        assert [(r["id"], r["final_score"]) for r in out] == [(8, 0.41)]

    def test_a_failing_backend_leaves_the_alias(self) -> None:
        out = _resolve(_engine(FakeBackend(RuntimeError("down"))), [_alias(90, 0.62, "stub", REG)])
        assert [r["id"] for r in out] == [90]

    def test_a_backend_without_the_method_uses_the_pool_only(self) -> None:
        class Plain:
            def __init__(self) -> None:
                self.config: dict[str, Any] = {}

        out = _resolve(_engine(Plain()), [_alias(90, 0.62, "stub", REG), _chunk(7, 0.4, "page", document=REG)])
        assert [r["id"] for r in out] == [7]
        out = _resolve(_engine(Plain()), [_alias(90, 0.62, "stub", REG)])
        assert [r["id"] for r in out] == [90]

    def test_no_query_vector_uses_the_pool_only(self) -> None:
        backend = FakeBackend([])
        results = [_alias(90, 0.62, "stub", REG)]
        _engine(backend)._resolve_retrieval_aliases(results, None, None, 0.0, None)
        assert backend.calls == []


# --- a real sqlite index ------------------------------------------------------

DIM = 4


def _vec(*values: float) -> bytes:
    v = np.asarray(values, dtype=np.float32)
    return bytes((v / np.linalg.norm(v)).astype(np.float32).tobytes())


def _build(chunks: list[dict[str, Any]]) -> str:
    from signalwire.search.index_builder import IndexBuilder

    fd, path = tempfile.mkstemp(suffix=".swsearch")
    os.close(fd)
    rows = [
        {
            "content": c["content"],
            "processed_content": c["content"].lower(),
            "keywords": [],
            "language": "en",
            "embedding": c["embedding"],
            "filename": c["filename"],
            "section": c.get("section"),
            "start_line": i,
            "end_line": i,
            "tags": c.get("tags", []),
            "metadata": {"chunk_index": i, **c.get("metadata", {})},
        }
        for i, c in enumerate(chunks)
    ]
    IndexBuilder()._create_database(path, rows, ["en"], ["test"], ["json"])
    return path


@pytest.fixture
def index_path() -> Any:
    paths: list[str] = []

    def make(chunks: list[dict[str, Any]]) -> str:
        paths.append(_build(chunks))
        return paths[-1]

    yield make
    for p in paths:
        Path(p).unlink()


QUERY = [1.0, 0.0, 0.0, 0.0]


class TestSqliteIndex:
    def test_alias_resolves_to_a_page_chunk_outside_the_pool(self, index_path: Any) -> None:
        chunks = [
            {"content": "Registration: register my business for 10DLC texting", "filename": "use_cases.json",
             "embedding": _vec(1.0, 0.05, 0, 0), "metadata": {"document": REG, "retrieval_alias": True}},
            {"content": "## Registration process\n1. Create a brand.", "filename": "reg.md", "section": "Registration process",
             "embedding": _vec(0.3, 1.0, 0, 0), "metadata": {"document": REG}},
            {"content": "## Fees", "filename": "reg.md", "embedding": _vec(0.1, 0, 1.0, 0), "metadata": {"document": REG}},
        ]
        # Enough closer chunks from other pages to keep the page out of the pool
        chunks.extend(
            {"content": f"filler {i}", "filename": f"f{i}.md",
             "embedding": _vec(1.0, 0, 0, 0.5 + i / 100), "metadata": {"document": f"page{i}"}}
            for i in range(40)
        )
        engine = SearchEngine(index_path=index_path(chunks))
        assert not any(r["content"].startswith("## Registration process")
                       for r in engine._vector_search(np.asarray(QUERY), 30))

        results = engine.search(QUERY, "zzzz", count=5)
        top = results[0]
        assert top["content"] == "## Registration process\n1. Create a brand."
        assert top["metadata"]["filename"] == "reg.md"
        assert top["metadata"]["metadata"]["chunk_index"] == 1
        assert top["metadata"]["matched_via"] == "Registration: register my business for 10DLC texting"
        assert not any("10DLC" in r["content"] for r in results)

    def test_several_aliases_and_the_page_collapse_to_one_result(self, index_path: Any) -> None:
        chunks = [
            {"content": "Registration: register for 10DLC", "filename": "use_cases.json",
             "embedding": _vec(1.0, 0.05, 0, 0), "metadata": {"document": REG, "retrieval_alias": True}},
            {"content": "Registration: brand registration", "filename": "use_cases.json",
             "embedding": _vec(1.0, 0.1, 0, 0), "metadata": {"document": REG, "retrieval_alias": True}},
            {"content": "## Registration process", "filename": "reg.md",
             "embedding": _vec(1.0, 0.4, 0, 0), "metadata": {"document": REG}},
            {"content": "Messaging rates", "filename": "pricing.md",
             "embedding": _vec(1.0, 0, 0.6, 0), "metadata": {"document": PRICING}},
        ]
        results = SearchEngine(index_path=index_path(chunks)).search(QUERY, "zzzz", count=5)
        assert [r["content"] for r in results] == ["## Registration process", "Messaging rates"]

    def test_tags_apply_to_the_fetched_chunk(self, index_path: Any) -> None:
        chunks = [
            {"content": "stub", "filename": "use_cases.json", "tags": ["sms"],
             "embedding": _vec(1.0, 0, 0, 0), "metadata": {"document": REG, "retrieval_alias": True}},
            {"content": "voice page chunk", "filename": "reg.md", "tags": ["voice"],
             "embedding": _vec(1.0, 0.2, 0, 0), "metadata": {"document": REG}},
            {"content": "sms page chunk", "filename": "reg.md", "tags": ["sms"],
             "embedding": _vec(0.2, 1.0, 0, 0), "metadata": {"document": REG}},
        ]
        engine = SearchEngine(index_path=index_path(chunks))
        best = engine._fetch_best_chunks(QUERY, [REG], ["sms"])
        assert [c["content"] for c in best.values()] == ["sms page chunk"]
        best = engine._fetch_best_chunks(QUERY, [REG], None)
        assert [c["content"] for c in best.values()] == ["voice page chunk"]

    def test_a_document_keyed_by_its_file(self, index_path: Any) -> None:
        chunks = [
            {"content": "stub", "filename": "use_cases.json",
             "embedding": _vec(1.0, 0, 0, 0), "metadata": {"source": "guide.md", "retrieval_alias": True}},
            {"content": "guide text", "filename": "guide.md", "embedding": _vec(0.5, 1.0, 0, 0)},
        ]
        engine = SearchEngine(index_path=index_path(chunks))
        best = engine._fetch_best_chunks(QUERY, ["guide.md"], None)
        assert [c["content"] for c in best.values()] == ["guide text"]

    def test_rank_weight_in_chunk_metadata_counts(self, index_path: Any) -> None:
        chunks = [
            {"content": "Commentary on outbound call pricing", "filename": "docs.json",
             "embedding": _vec(1.0, 0.05, 0, 0), "metadata": {"document": "commentary", "rank_weight": 0.5}},
            {"content": "Outbound call pricing card", "filename": "docs.json",
             "embedding": _vec(1.0, 0.2, 0, 0), "metadata": {"document": "card"}},
        ]
        results = SearchEngine(index_path=index_path(chunks)).search(QUERY, "zzzz", count=2)
        assert [r["content"] for r in results] == ["Outbound call pricing card", "Commentary on outbound call pricing"]

    def test_documents_in_one_file_are_not_penalised_as_one(self, index_path: Any) -> None:
        chunks = [
            {"content": f"card {i}", "filename": "pricing.json",
             "embedding": _vec(1.0, i / 10, 0, 0), "metadata": {"document": f"card{i}"}}
            for i in range(3)
        ]
        results = SearchEngine(index_path=index_path(chunks)).search(QUERY, "zzzz", count=3)
        assert [r["diversity_penalty"] for r in results] == [1.0, 1.0, 1.0]


def test_json_quoted_in_content_does_not_mark_an_alias(index_path: Any) -> None:
    import sqlite3

    quoted = 'An alias looks like: {"content": "x", "metadata": {"document": "https://x/p", "retrieval_alias": true}}'
    path = index_path([{"content": quoted, "filename": "guide.md", "embedding": _vec(1, 0, 0, 0),
                        "metadata": {"document": "https://x/guide"}}])
    with sqlite3.connect(path) as conn:
        (raw,) = conn.execute("SELECT metadata FROM chunks").fetchone()
    stored = json.loads(raw)
    assert "retrieval_alias" not in stored
    assert stored["document"] == "https://x/guide"
    results = SearchEngine(index_path=path).search(QUERY, "zzzz", count=1)
    assert [r["content"] for r in results] == [quoted]


class TestDiversityReselection:
    def test_a_result_is_never_returned_twice(self) -> None:
        # Top window of 3 holds one document; a result from another document
        # further down is swapped in, and the one it displaces moves down
        results = [_chunk(i, 0.9 - i / 100, f"a{i}", document="A") for i in range(1, 6)]
        results.append(_chunk(6, 0.6, "b", document="B"))
        out = SearchEngine.__new__(SearchEngine)._apply_diversity_penalties(results, 3)
        ids = [r["id"] for r in out]
        assert sorted(ids) == [1, 2, 3, 4, 5, 6]
        assert 6 in ids[:3]


def test_index_metadata_json_is_what_the_fixture_writes(index_path: Any) -> None:
    # Guards the fixture: the chunk's metadata is stored as given
    import sqlite3

    path = index_path([{"content": "x", "filename": "a.md", "embedding": _vec(1, 0, 0, 0),
                        "metadata": {"document": REG, "retrieval_alias": True}}])
    with sqlite3.connect(path) as conn:
        (raw,) = conn.execute("SELECT metadata FROM chunks").fetchone()
    assert json.loads(raw) == {"chunk_index": 0, "document": REG, "retrieval_alias": True}
