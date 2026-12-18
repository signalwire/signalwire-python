# AUTO-GENERATED from porting-sdk/rest-apis/space/openapi.yaml — DO NOT EDIT.
# Regenerate: python3 porting-sdk/scripts/generate_python_rest_types.py
"""Typed ``space`` REST resources, generated from the OpenAPI spec.

One resource class per spec collection: closed, typed ``create`` / ``update``
parameters (the explicit spec fields) and typed sub-operation methods, plus an
``extras`` escape hatch and a ``**_reserved_kw`` tail for unknown or reserved-word
wire fields.
"""

from __future__ import annotations

import builtins
from typing import TYPE_CHECKING, Any, Literal, cast
from collections.abc import Mapping

from .._base import BaseResource, CrudResource, _required_via_extras

if TYPE_CHECKING:
    from .._request_options import RequestOptions

    from .space_types_generated import (
        AddressCountryCode,
        Balance,
        BalanceAdjustment,
        BillingProfile,
        BillingStatement,
        BillingStatementPeriodList,
        GeographicPermission,
        LowBalanceSetting,
        Member,
        MemberCreate,
        MemberList,
        MemberProject,
        MemberProjectList,
        MemberUpdate,
        PaymentHistoryList,
        PaymentMethod,
        Space,
        Usage,
    )


class SpaceSettings(BaseResource):
    """Typed resource for ``/space`` (generated).

    Bound to ``/api/space``; construct it as ``SpaceSettings(http)`` with the client's
    HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/space")

    def get(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> Space:
        """Returns the space named by the request subdomain: its name, subdomain, verification and trial state, and timestamps.

        Everything under `/api/space` is space-wide, so no project appears in the path.
        A Personal access token acts only on the space whose subdomain was called; the
        same token sent to another subdomain resolves no membership and is rejected with
        `401`.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            The space named by the request subdomain.
        """
        return cast(
            "Space",
            self._http.get(
                self._base_path, params=params or None, request_options=request_options
            ),
        )

    def update(
        self,
        *,
        name: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> Space:
        """Renames the space.

        The subdomain cannot be changed through the API.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            name: The new name of the space. Must not be blank.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The space named by the request subdomain.
        """
        body: dict[str, Any] = {
            k: v for k, v in {"name": name}.items() if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "Space",
            self._http.put(self._base_path, body=body, request_options=request_options),
        )


class SpaceGeographicPermissions(BaseResource):
    """Typed resource for ``/space/geographic_permissions`` (generated).

    Bound to ``/api/space/geographic_permissions``; construct it as
    ``SpaceGeographicPermissions(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/space/geographic_permissions")

    def get(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> GeographicPermission:
        """Returns the countries the space has selected for international traffic, together with the countries it may select.

        The selection is read from the billing service, so the response is `502` when
        that service is unavailable.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            The countries the space has selected for international traffic, and the
            countries it may select.
        """
        return cast(
            "GeographicPermission",
            self._http.get(
                self._base_path, params=params or None, request_options=request_options
            ),
        )

    @_required_via_extras("countries")
    def update(
        self,
        *,
        countries: list[str],
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> GeographicPermission:
        """Replaces the selected countries with the array in the request.

        Codes outside `supported_countries` are dropped; if nothing supported remains,
        the request is rejected with `no_supported_countries`.

        Updating the selection additionally requires that the space is allowed to edit
        international settings. A space that is not receives `401` even when the token
        holder is an owner or admin.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            countries: The ISO 3166-1 alpha-2 country codes to select. The array
                replaces the current selection. Codes outside `supported_countries` are
                dropped, and if nothing supported remains the request is rejected with
                `no_supported_countries`.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The countries the space has selected for international traffic, and the
            countries it may select.
        """
        body: dict[str, Any] = {
            k: v for k, v in {"countries": countries}.items() if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "GeographicPermission",
            self._http.put(self._base_path, body=body, request_options=request_options),
        )


class SpaceBillingProfile(BaseResource):
    """Typed resource for ``/space/billing_profile`` (generated).

    Bound to ``/api/space/billing_profile``; construct it as
    ``SpaceBillingProfile(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/space/billing_profile")

    def get(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> BillingProfile:
        """Returns the billing address and contacts for the space.

        A profile that has never been configured is returned with `null` fields rather
        than a `404`.

        The billing endpoints are available when billing is managed in the space itself,
        which is the case for every ordinary space: if the Billing section appears in
        your Dashboard, you can use them. A space purchased through a cloud marketplace,
        or a suspended or deactivated space, receives `401`. A space deactivated for
        nonpayment keeps them so that its outstanding balance can be settled.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            The billing address and contacts for the space.
        """
        return cast(
            "BillingProfile",
            self._http.get(
                self._base_path, params=params or None, request_options=request_options
            ),
        )

    @_required_via_extras(
        "address_line1",
        "address_city",
        "address_state",
        "address_zip",
        "address_country",
        "company_name",
        "contact_name",
        "contact_email",
        "contact_phone",
    )
    def update(
        self,
        *,
        address_line1: str,
        address_city: str,
        address_state: str,
        address_zip: str,
        address_country: AddressCountryCode,
        company_name: str,
        contact_name: str,
        contact_email: list[str],
        contact_phone: str,
        address_line2: str | None = None,
        tax_id_number: str | None = None,
        monthly_invoices: bool | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> BillingProfile:
        """Replaces the billing profile.

        The update writes the whole profile, so send every field you want to keep.
        `contact_email` takes an array of one or more addresses.

        `tax_id_number` is required when the profile reports `tax_id_number_required:
        true`, which is the case on Enterprise spaces. On a postpay space,
        `monthly_invoices` is locked on and `false` is rejected with
        `monthly_invoices_locked`; the profile reports this as `monthly_invoices_locked:
        true` so a client does not have to infer it.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            address_line1: The first line of the billing address.
            address_city: The city of the billing address.
            address_state: The state, province, or region of the billing address.
            address_zip: The postal code of the billing address.
            address_country: The ISO 3166-1 alpha-2 country code of the billing address.
            company_name: The company name to show on statements.
            contact_name: The name of the billing contact.
            contact_email: The email addresses to send billing correspondence to. Must
                be an array (`contact_email_must_be_array`) with at least one address
                (`contact_email_missing`), each a valid email address
                (`contact_email_address_invalid`).
            contact_phone: The phone number of the billing contact.
            address_line2: The second line of the billing address.
            tax_id_number: The tax identification number to show on statements. Required
                when the profile reports `tax_id_number_required: true`, which is the
                case on Enterprise spaces.
            monthly_invoices: Whether to issue a monthly invoice. On a postpay space
                this is locked on, and `false` is rejected with
                `monthly_invoices_locked`.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The billing address and contacts for the space.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "address_line1": address_line1,
                "address_line2": address_line2,
                "address_city": address_city,
                "address_state": address_state,
                "address_zip": address_zip,
                "address_country": address_country,
                "company_name": company_name,
                "contact_name": contact_name,
                "contact_email": contact_email,
                "contact_phone": contact_phone,
                "tax_id_number": tax_id_number,
                "monthly_invoices": monthly_invoices,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "BillingProfile",
            self._http.put(self._base_path, body=body, request_options=request_options),
        )


class SpaceBillingStatements(BaseResource):
    """Typed resource for ``/space`` (generated).

    Bound to ``/api/space``; construct it as ``SpaceBillingStatements(http)`` with the
    client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/space")

    def list(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> BillingStatementPeriodList:
        """Lists the months a statement is available for, newest first.

        Each entry carries the path of that month's statement and the formats it can be
        downloaded in: a closed month is available as JSON, CSV, and PDF; the current
        month as JSON and CSV only.

        Statements are identified by calendar month rather than by an id. This list is
        not paged.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            The months a statement is available for, newest first.
        """
        return cast(
            "BillingStatementPeriodList",
            self._http.get(
                self._path("billing_statements"),
                params=params or None,
                request_options=request_options,
            ),
        )

    def get(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> BillingStatement:
        """Returns one month's statement as JSON: the totals for the month, company-wide usage by kind, and usage per project.

        Filter the breakdown with `kind` and `project`.
        `/api/space/billing_statement.json` returns the same response. For the same
        statement as a file, use [Download a statement as
        CSV](https://signalwire.com/docs/apis/rest/space/billing/get-billing-statement-csv)
        or [Download a statement as
        PDF](https://signalwire.com/docs/apis/rest/space/billing/get-billing-statement-pdf).

        The statement is computed on request from the usage reporting pipeline, so the
        response is `502` when that pipeline is unavailable.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``month``: The calendar month, as `YYYY-MM`. A month before the space
                  existed is rejected with `month_precedes_space_creation`, and a future
                  month with `month_is_in_the_future`.
                - ``kind[]``: Return only these usage kinds in `usage_by_kind` and in
                  each project's breakdown. Repeat the parameter for each kind.
                - ``project[]``: Restrict the per-project breakdown to these project
                  ids. Repeat the parameter for each project.

        Returns:
            One month's statement: the totals, company-wide usage by kind, and usage per
            project.
        """
        return cast(
            "BillingStatement",
            self._http.get(
                self._path("billing_statement"),
                params=params or None,
                request_options=request_options,
            ),
        )

    def get_csv(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> str:
        """Returns one month's statement as a CSV file named `billing_statement_YYYY-MM.csv`.

        The `kind` and `project` filters apply as they do to [Retrieve a
        statement](https://signalwire.com/docs/apis/rest/space/billing/get-billing-statement).

        The statement is computed on request from the usage reporting pipeline, so the
        response is `502` when that pipeline is unavailable.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``month``: The calendar month, as `YYYY-MM`. A month before the space
                  existed is rejected with `month_precedes_space_creation`, and a future
                  month with `month_is_in_the_future`.
                - ``kind[]``: Return only these usage kinds in `usage_by_kind` and in
                  each project's breakdown. Repeat the parameter for each kind.
                - ``project[]``: Restrict the per-project breakdown to these project
                  ids. Repeat the parameter for each project.

        Returns:
            The response body as text (``text/csv``).
        """
        return self._http.get_text(
            self._path("billing_statement.csv"),
            params=params or None,
            request_options=request_options,
            headers={"Accept": "text/csv"},
        )

    def get_pdf(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> str:
        """Return the URL this endpoint redirects to.

        The ``Location`` of its redirect, returned without following it or downloading
        anything; fetch it with any HTTP client. Raises :class:`SignalWireRestError` for
        an error status.

        Redirects to the stored PDF of one month's statement. The response is a `302`
        whose `Location` header is the download URL, so your client must follow
        redirects.

        Only a closed month has a PDF. The current month is rejected with
        `pdf_requires_a_closed_month`; check `formats` in [List statement
        periods](https://signalwire.com/docs/apis/rest/space/billing/list-billing-statements)
        before requesting one.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``month``: The calendar month, as `YYYY-MM`. A month before the space
                  existed is rejected with `month_precedes_space_creation`, and a future
                  month with `month_is_in_the_future`.

        Returns:
            The redirect target URL (the response's ``Location`` header).
        """
        return self._http.get_redirect_location(
            self._path("billing_statement.pdf"),
            params=params or None,
            request_options=request_options,
        )


class SpaceUsage(BaseResource):
    """Typed resource for ``/space/usage`` (generated).

    Bound to ``/api/space/usage``; construct it as ``SpaceUsage(http)`` with the
    client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/space/usage")

    def get(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> Usage:
        """Returns company-wide usage for a month: the total, usage by kind, and usage per project.

        `month` defaults to the current month, so calling with no parameters returns
        usage so far this month.

        Usage is computed on request from the usage reporting pipeline, so the response
        is `502` when that pipeline is unavailable.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``month``: The calendar month, as `YYYY-MM`. Defaults to the current
                  month. A month before the space existed is rejected with
                  `month_precedes_space_creation`, and a future month with
                  `month_is_in_the_future`.

        Returns:
            Company-wide usage for a month, in total, by kind, and per project.
        """
        return cast(
            "Usage",
            self._http.get(
                self._base_path, params=params or None, request_options=request_options
            ),
        )


class SpacePaymentHistory(BaseResource):
    """Typed resource for ``/space/payment_history`` (generated).

    Bound to ``/api/space/payment_history``; construct it as
    ``SpacePaymentHistory(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/space/payment_history")

    def list(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> PaymentHistoryList:
        """Lists the balance adjustments recorded for the space: top-ups, auto top-ups, and credits or debits applied by SignalWire.

        Narrow the range with `created_after` and `created_before`. Results are paged;
        follow the `links.next` URL for the next page, which carries the filters and the
        `page_token` for you.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``created_after``: Return only adjustments recorded after this date
                  (`YYYY-MM-DD`) or ISO 8601 timestamp.
                - ``created_before``: Return only adjustments recorded before this date
                  (`YYYY-MM-DD`) or ISO 8601 timestamp.
                - ``page_number``: The page index. Any value above 0 also requires
                  `page_token`.
                - ``page_size``: The number of results per page.
                - ``page_token``: The cursor for any page after the first, taken from
                  the `links.next` URL of the previous response.

        Returns:
            A page of balance adjustments.
        """
        return cast(
            "PaymentHistoryList",
            self._http.get(
                self._base_path, params=params or None, request_options=request_options
            ),
        )


class SpaceMembers(
    CrudResource["MemberList", "Member", "MemberCreate", "MemberUpdate"]
):
    """Typed resource for ``/space/members`` (generated).

    Bound to ``/api/space/members``; construct it as ``SpaceMembers(http)`` with the
    client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/space/members")

    @_required_via_extras("email", "role")
    def create(  # type: ignore[override]
        self,
        *,
        email: str,
        role: Literal["admin", "employee"],
        name: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> Member:
        """Sends an invitation to join the space.

        The member exists immediately with `activated: false` and activates by accepting
        the invitation.

        Only `admin` and `employee` can be assigned; `owner` is rejected with
        `invalid_role`. Give a new member access to projects with [Enable a member for a
        project](https://signalwire.com/docs/apis/rest/space/members/enable-member-project).

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            email: The email address to invite. Must be a valid address that does not
                already belong to a member of the space (`already_a_member`).
            role: The role to assign: `admin` or `employee`. `owner` cannot be assigned
                (`invalid_role`).
            name: The member's name.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            A membership in the space.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {"email": email, "role": role, "name": name}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "Member",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        name: str | None = None,
        role: Literal["admin", "employee"] | None = None,
        job_title: Literal["entrepreneur", "product_manager", "developer", "other"]
        | None
        | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> Member:
        """Changes a member's name, role, or job title.

        `PUT` is accepted on the same path with identical semantics.

        The owner's role cannot be changed (`cannot_change_the_owners_role`), and
        `owner` cannot be assigned to anyone else.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            id: The unique identifier of the membership.
            name: The member's name.
            role: The role to assign: `admin` or `employee`. The owner's role cannot be
                changed (`cannot_change_the_owners_role`).
            job_title: The member's job title.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            A membership in the space.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {"name": name, "role": role, "job_title": job_title}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "Member",
            self._http.patch(
                self._path(id), body=body, request_options=request_options
            ),
        )

    def list_projects(
        self,
        member_id: str,
        *,
        request_options: RequestOptions | None = None,
        **params: Any,
    ) -> MemberProjectList:
        """Lists the root projects a member is enabled for.

        Each entry carries the subprojects reached through that enablement, since access
        to a root project includes all of its subprojects.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            member_id: The unique identifier of the membership.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``page_number``: The page index. Any value above 0 also requires
                  `page_token`.
                - ``page_size``: The number of results per page.
                - ``page_token``: The cursor for any page after the first, taken from
                  the `links.next` URL of the previous response.

        Returns:
            A page of the root projects a member is enabled for.
        """
        return cast(
            "MemberProjectList",
            self._http.get(
                self._path(member_id, "projects"),
                params=params or None,
                request_options=request_options,
            ),
        )

    def enable_project(
        self,
        member_id: str,
        project_id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> MemberProject:
        """Gives a member access to a root project and, through it, to all of the project's subprojects.

        The call is idempotent: repeating it leaves the same single enablement in place
        and returns `200` again.

        Enablement applies to root projects only. Naming a subproject is rejected with
        `subproject_access_is_inherited_from_root`, and the message names the root
        project to enable instead.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            member_id: The unique identifier of the membership.
            project_id: The unique identifier of a root project. A subproject is
                rejected with `subproject_access_is_inherited_from_root`, since access
                to a root project already includes all of its subprojects.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            A root project a member is enabled for, with the subprojects reached through
            that enablement.
        """
        return cast(
            "MemberProject",
            self._http.put(
                self._path(member_id, "projects", project_id),
                request_options=request_options,
            ),
        )

    def disable_project(
        self,
        member_id: str,
        project_id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> dict[str, Any]:
        """Removes a member's access to a root project and its subprojects.

        The call is idempotent: repeating it for a project the member is not enabled for
        still returns `204`.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            member_id: The unique identifier of the membership.
            project_id: The unique identifier of a root project. A subproject is
                rejected with `subproject_access_is_inherited_from_root`, since access
                to a root project already includes all of its subprojects.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The decoded JSON response (an empty dict when the server sends no body).
        """
        return cast(
            "dict[str, Any]",
            self._http.delete(
                self._path(member_id, "projects", project_id),
                request_options=request_options,
            ),
        )


class SpaceBalance(BaseResource):
    """Typed resource for ``/space/balance`` (generated).

    Bound to ``/api/space/balance``; construct it as ``SpaceBalance(http)`` with the
    client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/space/balance")

    def get(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> Balance:
        """Returns the current balance, the low balance threshold, and whether auto top-up is enabled.

        Each amount is given in microdollars (millionths of a US dollar) and again in
        dollars.

        The balance is read from the billing service, so the response is `502` when that
        service is unavailable.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            The current balance of the space and its auto top-up state.
        """
        return cast(
            "Balance",
            self._http.get(
                self._base_path, params=params or None, request_options=request_options
            ),
        )

    @_required_via_extras("amount_in_microdollars", "payment_method_id")
    def create_top_up(
        self,
        *,
        idempotency_key: str,
        amount_in_microdollars: int,
        payment_method_id: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> BalanceAdjustment:
        """Charges one of the space's payment methods and deposits the amount to the balance.

        The minimum is 5,000,000 microdollars (5.00 USD), and the amount must be a whole
        number of cents.

        Every top-up needs an `Idempotency-Key` header, a key you generate, so the
        request is safe to retry. Repeating a request with the same key and the same
        body replays the original top-up and returns `200` with the same balance
        adjustment instead of charging the card again; the first successful request
        returns `201`. The same key with a different body is rejected with `400`, and a
        top-up still in flight for that key returns `409`.

        A declined card returns `422` with the processor's `decline_code` rather than
        the standard validation body. Cards are added in the Dashboard; [List payment
        methods](https://signalwire.com/docs/apis/rest/space/billing/list-payment-methods)
        returns the ids to charge.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            idempotency_key: A key you generate that makes the top-up safe to retry.
                Reusing it with the same body replays the original top-up; reusing it
                with a different body is rejected. Sent as the ``Idempotency-Key``
                request header.
            amount_in_microdollars: The amount to charge and deposit, in microdollars.
                At least 5,000,000 (5.00 USD) and a whole number of cents, so a multiple
                of 10,000.
            payment_method_id: The payment method to charge. Must name a payment method
                on this space (`payment_method_invalid`). List them with [List payment
                methods](https://signalwire.com/docs/apis/rest/space/billing/list-payment-methods).
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            A change to the space balance: a top-up, an auto top-up, or a credit or
            debit applied by SignalWire.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "amount_in_microdollars": amount_in_microdollars,
                "payment_method_id": payment_method_id,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "BalanceAdjustment",
            self._http.post(
                self._path("top_ups"),
                body=body,
                request_options=request_options,
                headers={"Idempotency-Key": idempotency_key},
            ),
        )


class SpaceLowBalanceSetting(BaseResource):
    """Typed resource for ``/space/low_balance_setting`` (generated).

    Bound to ``/api/space/low_balance_setting``; construct it as
    ``SpaceLowBalanceSetting(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/space/low_balance_setting")

    def get(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> LowBalanceSetting:
        """Returns how the space is notified when its balance falls below the threshold, and how auto top-up is configured.

        A space that has never configured a threshold reports the platform default.

        The settings are read from the billing service, so the response is `502` when
        that service is unavailable.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            How the space is notified when its balance falls below the threshold, and
            whether it tops itself up automatically.
        """
        return cast(
            "LowBalanceSetting",
            self._http.get(
                self._base_path, params=params or None, request_options=request_options
            ),
        )

    def update(
        self,
        *,
        threshold_in_microdollars: int | None = None,
        send_email: bool | None = None,
        send_webhook: bool | None = None,
        webhook_url: str | None = None,
        webhook_method: Literal["GET", "POST"] | None = None,
        send_topup: bool | None = None,
        topup_amount_in_microdollars: int | None = None,
        topup_payment_method_id: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> LowBalanceSetting:
        """Replaces the low balance notification and auto top-up settings.

        The update writes the whole setting, so send every field you want to keep;
        omitted fields take their defaults.

        When `send_topup` is `true`, `topup_amount_in_microdollars` and
        `topup_payment_method_id` are required. The threshold must be a whole number of
        cents between 5,000,000 and 1,000,000,000,000 microdollars, and the top-up
        amount a whole number of cents of at least 10,000,000 microdollars (10.00 USD).
        Some spaces are required to keep auto top-up on; disabling it there is rejected
        with `send_topup_cannot_be_disabled`.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            threshold_in_microdollars: The balance, in microdollars, below which
                notifications and auto top-up trigger. A whole number of cents, at least
                5,000,000 (5.00 USD) and at most 1,000,000,000,000 (1,000,000 USD).
                Defaults to the platform default when omitted.
            send_email: Whether to send an email when the balance falls below the
                threshold.
            send_webhook: Whether to send a webhook when the balance falls below the
                threshold.
            webhook_url: The URL to send the low balance webhook to. Required when
                `send_webhook` is `true` (`webhook_url_missing`).
            webhook_method: The HTTP method for the low balance webhook: `GET` or
                `POST`.
            send_topup: Whether to top the balance up automatically when it falls below
                the threshold. Some spaces are required to keep auto top-up on;
                disabling it there is rejected with `send_topup_cannot_be_disabled`.
            topup_amount_in_microdollars: The amount, in microdollars, to deposit on
                each auto top-up. Required when `send_topup` is `true`
                (`topup_amount_missing`). A whole number of cents and at least
                10,000,000 (10.00 USD).
            topup_payment_method_id: The payment method to charge on each auto top-up.
                Required when `send_topup` is `true` (`topup_payment_method_missing`)
                and must name a payment method on this space
                (`topup_payment_method_invalid`).
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            How the space is notified when its balance falls below the threshold, and
            whether it tops itself up automatically.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "threshold_in_microdollars": threshold_in_microdollars,
                "send_email": send_email,
                "send_webhook": send_webhook,
                "webhook_url": webhook_url,
                "webhook_method": webhook_method,
                "send_topup": send_topup,
                "topup_amount_in_microdollars": topup_amount_in_microdollars,
                "topup_payment_method_id": topup_payment_method_id,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "LowBalanceSetting",
            self._http.put(self._base_path, body=body, request_options=request_options),
        )


class SpacePaymentMethods(BaseResource):
    """Typed resource for ``/space/payment_methods`` (generated).

    Bound to ``/api/space/payment_methods``; construct it as
    ``SpacePaymentMethods(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/space/payment_methods")

    def list(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> builtins.list[PaymentMethod]:
        """Lists the cards on file for the space as a bare array, not a paged envelope.

        Use a card's `id` as `payment_method_id` in [Top up the
        balance](https://signalwire.com/docs/apis/rest/space/balance/create-top-up) or
        as `topup_payment_method_id` in [Update low balance
        settings](https://signalwire.com/docs/apis/rest/space/balance/update-low-balance-setting).

        Adding a card is not part of this API. Cards are added in the Dashboard.

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            A card on file for the space.
        """
        return cast(
            "builtins.list[PaymentMethod]",
            self._http.get(
                self._base_path, params=params or None, request_options=request_options
            ),
        )

    def delete(
        self, id: str, *, request_options: RequestOptions | None = None
    ) -> dict[str, Any]:
        """Removes a card from the space.

        The card that auto top-up charges cannot be deleted
        (`payment_method_is_active_topup_source`); point auto top-up at another card or
        disable it first with [Update low balance
        settings](https://signalwire.com/docs/apis/rest/space/balance/update-low-balance-setting).

        **Permissions**

        Authenticate with a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        whose holder is an owner or admin of the space. A project API token is not
        accepted on this endpoint, and a Personal access token has no scopes: the
        holder's role in the space is the whole authorization decision.

        Args:
            id: The unique identifier of the payment method.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The decoded JSON response (an empty dict when the server sends no body).
        """
        return cast(
            "dict[str, Any]",
            self._http.delete(self._path(id), request_options=request_options),
        )
