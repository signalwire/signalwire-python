# AUTO-GENERATED from porting-sdk/rest-apis/relay-rest/openapi.yaml — DO NOT EDIT.
# Regenerate: python3 porting-sdk/scripts/generate_python_rest_types.py
"""Typed ``relay-rest`` REST resources, generated from the OpenAPI spec.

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

    from .relay_rest_types_generated import (
        AddressCountryCode,
        AddressListResponse,
        AddressResponse,
        AddressType,
        AssignedNumberListResponse,
        AvailablePhoneNumbersResponse,
        BrandListResponse,
        BrandResponse,
        CampaignListResponse,
        CampaignResponse,
        CompanyVertical,
        CreateCspBrandRequest,
        CreateManagedBrandRequest,
        CreateManagedCampaignRequest,
        CreateNumberGroupRequest,
        CreatePartnerCampaignRequest,
        CreateQueueRequest,
        CreateVerifiedCallerIDRequest,
        HttpMethod,
        LegalEntityType,
        MfaResponse,
        MfaVerifyResponse,
        NumberGroupListResponse,
        NumberGroupMembershipListResponse,
        NumberGroupMembershipResponse,
        NumberGroupResponse,
        OrderListResponse,
        OrderResponse,
        PhoneNumberCallHandlerRequest,
        PhoneNumberCnamResponse,
        PhoneNumberListResponse,
        PhoneNumberLookupResponse,
        PhoneNumberMessageHandler,
        PhoneNumberResponse,
        PurchasePhoneNumberRequest,
        QueueListResponse,
        QueueMemberListResponse,
        QueueMemberResponse,
        QueueResponse,
        Recording,
        RecordingListResponse,
        ShortCodeListResponse,
        ShortCodeMessageHandler,
        ShortCodeResponse,
        SipProfileResponse,
        UpdateNumberGroupRequest,
        UpdatePhoneNumberRequest,
        UpdateQueueRequest,
        UpdateVerifiedCallerIDRequest,
        VerifiedCallerIDListResponse,
        VerifiedCallerIDResponse,
        uuid,
    )


class Addresses(BaseResource):
    """Typed resource for ``/addresses`` (generated).

    Bound to ``/api/relay/rest/addresses``; construct it as ``Addresses(http)`` with the
    client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/relay/rest/addresses")

    def list(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> AddressListResponse:
        """Lists the physical E911 service addresses stored in your SignalWire project.

        An E911 address represents the real-world location emergency services should
        receive for a phone number; create and validate one before assigning it to that
        number. Resource addresses and SIP Addresses are callable routing handles, not
        emergency locations. Results are sorted by creation date, most recent first.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``filter_label``: Filter addresses by label (partial match).
                - ``page_number``: The page number to retrieve (0-indexed).
                - ``page_size``: The number of items per page (1-1000).
                - ``page_token``: Token for cursor-based pagination. Required when
                  page_number > 0.

        Returns:
            Response containing a list of addresses.
        """
        return cast(
            "AddressListResponse",
            self._http.get(
                self._base_path, params=params or None, request_options=request_options
            ),
        )

    @_required_via_extras(
        "label",
        "country",
        "first_name",
        "last_name",
        "street_number",
        "street_name",
        "city",
        "state",
        "postal_code",
    )
    def create(
        self,
        *,
        label: str,
        country: AddressCountryCode,
        first_name: str,
        last_name: str,
        street_number: str,
        street_name: str,
        city: str,
        state: str,
        postal_code: str,
        address_type: AddressType | None = None,
        address_number: str | None = None,
        emergency_enabled: bool | None = None,
        auto_correct_address: bool | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> AddressResponse:
        """Creates a physical E911 service address that can be assigned to an owned phone number for emergency calling.

        Use it before [Assign an E911 address to a phone
        number](https://signalwire.com/docs/apis/rest/e-911-addresses/assign-e-911-address)
        when emergency services need the caller's registered street location. Do not use
        this endpoint for a resource address or SIP URI.

        When `emergency_enabled=true` and the address is in the US (`country` = `US`),
        the address is validated against the carrier. A valid or auto-corrected address
        is stored (`validated: true`). An address the carrier cannot validate — or a
        correctable address when `auto_correct_address=false` — is rejected with a `422`
        whose body includes an `errors` array and a `candidates` array of suggested
        addresses (each with `street_number`, `street_name`, `city`, `state`,
        `postal_code`). Carrier validation applies to US addresses only: a non-US
        address is stored normally, with `emergency_enabled` returned as `false`.
        Requests without `emergency_enabled` are stored without carrier validation.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            label: A friendly name given to the address to help distinguish and search
                for different addresses within your project. When the address is
                assigned to a phone number for E911, this label is also sent to the
                carrier as the caller name. The emergency network limits that field to
                32 characters, so longer labels are truncated to the first 32 characters
                before being sent. Truncation affects only the name shown to the
                dispatcher, never the address used to route the call.
            country: The ISO 3166 Alpha 2 country code.
            first_name: First name of the occupant associated with this address.
            last_name: Last name of the occupant associated with this address.
            street_number: The number portion of the street address.
            street_name: The name portion of the street address.
            city: The city portion of the street address.
            state: The state/province/region of the street address. In the USA and
                Canada, use the two-letter abbreviated form.
            postal_code: The postal code of the street address.
            address_type: If the address is divided into multiple sub-addresses, this
                identifies how the address is divided. Possible values are: Apartment,
                Basement, Building, Department, Floor, Office, Penthouse, Suite,
                Trailer, Unit.
            address_number: If the address is divided into multiple sub-addresses, this
                identifies the particular sub-address.
            emergency_enabled: When true (US, with a street number), the address is
                validated for E911 with the carrier.
            auto_correct_address: Whether the address may be corrected during
                validation.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single address.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "label": label,
                "country": country,
                "first_name": first_name,
                "last_name": last_name,
                "street_number": street_number,
                "street_name": street_name,
                "address_type": address_type,
                "address_number": address_number,
                "city": city,
                "state": state,
                "postal_code": postal_code,
                "emergency_enabled": emergency_enabled,
                "auto_correct_address": auto_correct_address,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "AddressResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def get(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> AddressResponse:
        """Retrieves the details of an Address that has been previously created.

        Use the unique ID that was returned from your previous request to identify the
        specific instance.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the address.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            Response containing a single address.
        """
        return cast(
            "AddressResponse",
            self._http.get(
                self._path(id), params=params or None, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        *,
        label: str | None = None,
        country: AddressCountryCode | None = None,
        first_name: str | None = None,
        last_name: str | None = None,
        street_number: str | None = None,
        street_name: str | None = None,
        address_type: AddressType | None = None,
        address_number: str | None = None,
        city: str | None = None,
        state: str | None = None,
        postal_code: str | None = None,
        emergency_enabled: bool | None = None,
        auto_correct_address: bool | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> AddressResponse:
        """Changes a physical E911 service location and performs carrier validation when requested.

        Assigning the updated location to a phone number remains a separate
        [phone-number
        operation](https://signalwire.com/docs/apis/rest/e-911-addresses/assign-e-911-address).

        When `emergency_enabled=true` and the address is in the US (`country` = `US`),
        the address is validated against the carrier. A valid or auto-corrected address
        is stored (`validated: true`). An address the carrier cannot validate — or a
        correctable address when `auto_correct_address=false` — is rejected with a `422`
        whose body includes an `errors` array and a `candidates` array of suggested
        addresses (each with `street_number`, `street_name`, `city`, `state`,
        `postal_code`). Carrier validation applies to US addresses only: a non-US
        address is stored normally, with `emergency_enabled` returned as `false`.
        Requests without `emergency_enabled` are stored without carrier validation.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the address.
            label: A friendly name given to the address to help distinguish and search
                for different addresses within your project. When the address is
                assigned to a phone number for E911, this label is also sent to the
                carrier as the caller name. The emergency network limits that field to
                32 characters, so longer labels are truncated to the first 32 characters
                before being sent. Truncation affects only the name shown to the
                dispatcher, never the address used to route the call.
            country: The ISO 3166 Alpha 2 country code.
            first_name: First name of the occupant associated with this address.
            last_name: Last name of the occupant associated with this address.
            street_number: The number portion of the street address.
            street_name: The name portion of the street address.
            address_type: If the address is divided into multiple sub-addresses, this
                identifies how the address is divided. Possible values are: Apartment,
                Basement, Building, Department, Floor, Office, Penthouse, Suite,
                Trailer, Unit.
            address_number: If the address is divided into multiple sub-addresses, this
                identifies the particular sub-address.
            city: The city portion of the street address.
            state: The state/province/region of the street address. In the USA and
                Canada, use the two-letter abbreviated form.
            postal_code: The postal code of the street address.
            emergency_enabled: Applies to US addresses only. When `true` and `country`
                is `US`, the address is validated against the carrier before it is
                stored. For any other `country` the flag is ignored and the response
                returns `emergency_enabled: false`. Defaults to `false`, which stores
                the address without carrier validation.
            auto_correct_address: When the carrier suggests a corrected version of the
                address, `true` (the default) stores the corrected address; `false`
                rejects the request with the suggestion returned as candidates.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single address.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "label": label,
                "country": country,
                "first_name": first_name,
                "last_name": last_name,
                "street_number": street_number,
                "street_name": street_name,
                "address_type": address_type,
                "address_number": address_number,
                "city": city,
                "state": state,
                "postal_code": postal_code,
                "emergency_enabled": emergency_enabled,
                "auto_correct_address": auto_correct_address,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "AddressResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )

    def delete(
        self, id: str, *, request_options: RequestOptions | None = None
    ) -> dict[str, Any]:
        """Permanently deletes a physical E911 service address by ID.

        Use it when the emergency location record is no longer needed; use [Remove the
        E911 address from a phone
        number](https://signalwire.com/docs/apis/rest/e-911-addresses/remove-e-911-address)
        when only the number's assignment should be removed. Resource addresses and SIP
        Addresses have separate delete operations.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the address.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The decoded JSON response (an empty dict when the server sends no body).
        """
        return cast(
            "dict[str, Any]",
            self._http.delete(self._path(id), request_options=request_options),
        )


class ImportedNumbers(BaseResource):
    """Typed resource for ``/imported_phone_numbers`` (generated).

    Bound to ``/api/relay/rest/imported_phone_numbers``; construct it as
    ``ImportedNumbers(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/relay/rest/imported_phone_numbers")

    @_required_via_extras("number", "number_type")
    def create(
        self,
        *,
        number: str,
        number_type: Literal["longcode", "tollfree"],
        capabilities: list[Literal["sms", "voice", "fax", "mms"]] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> PhoneNumberResponse:
        """Imports a phone number that remains hosted with another provider into the SignalWire project and enables the requested capabilities.

        Use this Partner API when bringing externally hosted inventory; use [Purchase
        phone
        number](https://signalwire.com/docs/apis/rest/phone-numbers/purchase-phone-number)
        for SignalWire inventory.

        **Note:** This is a **Partner API**. To enable it on your SignalWire Space,
        contact [Sales](https://signalwire.com/company/contact).

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            number: The phone number to import in E.164 format. Number must be between 5
                and 30 characters with no special characters besides a leading +.
            number_type: The type of phone number being imported.
            capabilities: The capabilities to enable for this phone number. Can include
                any combination of SMS, Voice, Fax, and MMS. If not provided, defaults
                to all capabilities.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single phone number.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "number": number,
                "number_type": number_type,
                "capabilities": capabilities,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "PhoneNumberResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )


class Lookup(BaseResource):
    """Typed resource for ``/lookup`` (generated).

    Bound to ``/api/relay/rest/lookup``; construct it as ``Lookup(http)`` with the
    client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/relay/rest/lookup")

    def phone_number(
        self,
        e164_number: str,
        *,
        request_options: RequestOptions | None = None,
        **params: Any,
    ) -> PhoneNumberLookupResponse:
        """This endpoint allows you to look up validity and formatting information about a number.

        You can optionally lookup additional information about the number such as
        carrier and caller ID data.

        **Permissions**

        No API token scope is required to make a successful request to this endpoint.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            e164_number: The phone number in E.164 format.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``include``: Further number information to include in the response,
                  some of which are billable. You can specify: carrier (Lookup full
                  carrier information for the number), cnam (Lookup Caller ID
                  information for the number). Separate multiple values with a comma:
                  include=carrier,cnam.

        Returns:
            Response containing phone number lookup result.
        """
        return cast(
            "PhoneNumberLookupResponse",
            self._http.get(
                self._path("phone_number", e164_number),
                params=params or None,
                request_options=request_options,
            ),
        )


class Mfa(BaseResource):
    """Typed resource for ``/mfa`` (generated).

    Bound to ``/api/relay/rest/mfa``; construct it as ``Mfa(http)`` with the client's
    HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/relay/rest/mfa")

    @_required_via_extras("to")
    def sms(
        self,
        *,
        to: str,
        from_: str | None = None,
        message: str | None = None,
        token_length: int | None = None,
        valid_for: int | None = None,
        max_attempts: int | None = None,
        allow_alphas: bool | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> MfaResponse:
        """Creates a multi-factor authentication request and sends its code to the destination by SMS.

        Use it when an application must verify possession of a text-capable phone
        number; save the returned request ID and submit the code to [Verify MFA
        token](https://signalwire.com/docs/apis/rest/multi-factor-authentication/verify-mfa-token).
        Use the voice-call operation when the recipient cannot receive SMS.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Management_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            to: The E164 number to use as the destination.
            from_: The E164 number from your account to use as the origin of the
                message. SignalWire will use a special verified number if not specified.
                Sent as the wire key ``from``.
            message: Specify a custom message to send before the token. The message must
                fit within one segment; either 160 characters or 70 characters when
                using non-GSM symbols.
            token_length: The number of characters in the token, from 4 to 20. Defaults
                to 6.
            valid_for: The number of seconds the token is considered valid for. Defaults
                to 3600, with a maximum of 604800.
            max_attempts: The number of allowed verification attempts, including the
                first one, from 1 to 20. Defaults to 3.
            allow_alphas: Set to true or false, whether to include letters or just
                numbers in the token. Defaults to false (numbers only).
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            MFA response model.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "to": to,
                "from": from_,
                "message": message,
                "token_length": token_length,
                "valid_for": valid_for,
                "max_attempts": max_attempts,
                "allow_alphas": allow_alphas,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "MfaResponse",
            self._http.post(
                self._path("sms"), body=body, request_options=request_options
            ),
        )

    @_required_via_extras("to")
    def call(
        self,
        *,
        to: str,
        from_: str | None = None,
        message: str | None = None,
        token_length: int | None = None,
        valid_for: int | None = None,
        max_attempts: int | None = None,
        allow_alphas: bool | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> MfaResponse:
        """Creates a multi-factor authentication request and delivers its code in a voice call.

        Use it when the destination cannot receive SMS or voice delivery is preferred;
        save the returned request ID and submit the code to [Verify MFA
        token](https://signalwire.com/docs/apis/rest/multi-factor-authentication/verify-mfa-token).
        Use the SMS operation for text delivery.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Management_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            to: The E164 number to use as the destination.
            from_: The E164 number from your account to use as the origin of the
                message. SignalWire will use a special verified number if not specified.
                Sent as the wire key ``from``.
            message: Specify a custom message to send before the token. The message must
                fit within one segment; either 160 characters or 70 characters when
                using non-GSM symbols.
            token_length: The number of characters in the token, from 4 to 20. Defaults
                to 6.
            valid_for: The number of seconds the token is considered valid for. Defaults
                to 3600, with a maximum of 604800.
            max_attempts: The number of allowed verification attempts, including the
                first one, from 1 to 20. Defaults to 3.
            allow_alphas: Set to true or false, whether to include letters or just
                numbers in the token. Defaults to false (numbers only).
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            MFA response model.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "to": to,
                "from": from_,
                "message": message,
                "token_length": token_length,
                "valid_for": valid_for,
                "max_attempts": max_attempts,
                "allow_alphas": allow_alphas,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "MfaResponse",
            self._http.post(
                self._path("call"), body=body, request_options=request_options
            ),
        )

    @_required_via_extras("token")
    def verify(
        self,
        mfa_request_id: str,
        *,
        token: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> MfaVerifyResponse:
        """Checks a submitted code against the multi-factor authentication request identified in the path.

        Use it after requesting delivery by SMS or voice call and before granting the
        user access. The request's configured lifetime and attempt limit determine
        whether further verification is allowed.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Management_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            mfa_request_id: The MFA request ID.
            token: The token to verify.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            MFA verification response model.
        """
        body: dict[str, Any] = {
            k: v for k, v in {"token": token}.items() if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "MfaVerifyResponse",
            self._http.post(
                self._path(mfa_request_id, "verify"),
                body=body,
                request_options=request_options,
            ),
        )


class NumberGroups(
    CrudResource[
        "NumberGroupListResponse",
        "NumberGroupResponse",
        "CreateNumberGroupRequest",
        "UpdateNumberGroupRequest",
    ]
):
    """Typed resource for ``/number_groups`` (generated).

    Bound to ``/api/relay/rest/number_groups``; construct it as ``NumberGroups(http)``
    with the client's HTTP transport.
    """

    _update_method = "PUT"

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/relay/rest/number_groups")

    @_required_via_extras("name")
    def create(  # type: ignore[override]
        self,
        *,
        name: str,
        sticky_sender: bool | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> NumberGroupResponse:
        """Creates a named pool for project-owned phone numbers, with optional sticky-sender behavior.

        Use it when outbound traffic should select from a managed group rather than one
        fixed number; add numbers afterward with [Create number group
        membership](https://signalwire.com/docs/apis/rest/number-groups/create-number-group-membership).
        This operation does not purchase phone numbers.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            name: The name given to the number group. Helps to distinguish different
                groups within your project.
            sticky_sender: Whether the number group uses the same 'From' number for
                outbound requests to a number, or chooses a random one.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single number group.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {"name": name, "sticky_sender": sticky_sender}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "NumberGroupResponse",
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
        sticky_sender: bool | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> NumberGroupResponse:
        """Changes how a project Number Group is identified or selects a consistent sender for a recipient.

        Add or remove individual phone numbers through the Number Group Membership
        operations instead.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the number group.
            name: The name given to the number group. Helps to distinguish different
                groups within your project.
            sticky_sender: Whether the number group uses the same 'From' number for
                outbound requests to a number, or chooses a random one.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single number group.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {"name": name, "sticky_sender": sticky_sender}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "NumberGroupResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )

    def list_memberships(
        self,
        number_group_id: str,
        *,
        request_options: RequestOptions | None = None,
        **params: Any,
    ) -> NumberGroupMembershipListResponse:
        """Lists the project-owned phone numbers that belong to one Number Group.

        Use it to understand which senders make up the pool; use [List phone
        numbers](https://signalwire.com/docs/apis/rest/phone-numbers/list-phone-numbers)
        for all numbers owned by the project.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            number_group_id: Unique ID of the number group.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``page_number``: The page number to retrieve.
                - ``page_size``: The number of results per page.
                - ``page_token``: Token for cursor-based pagination.

        Returns:
            Response containing a list of number group memberships.
        """
        return cast(
            "NumberGroupMembershipListResponse",
            self._http.get(
                self._path(number_group_id, "number_group_memberships"),
                params=params or None,
                request_options=request_options,
            ),
        )

    @_required_via_extras("phone_number_id")
    def add_membership(
        self,
        number_group_id: str,
        *,
        phone_number_id: uuid,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> NumberGroupMembershipResponse:
        """Adds one project-owned phone number to a Number Group by phone-number ID.

        Use it to build or expand a sender pool after creating the group; this operation
        does not purchase or import the number. A phone number can belong to more than
        one group.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            number_group_id: Unique ID of the number group.
            phone_number_id: The phone number ID to add to the group.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single number group membership.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {"phone_number_id": phone_number_id}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "NumberGroupMembershipResponse",
            self._http.post(
                self._path(number_group_id, "number_group_memberships"),
                body=body,
                request_options=request_options,
            ),
        )

    def get_membership(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> NumberGroupMembershipResponse:
        """Retrieves one Number Group Membership by ID so you can inspect the link between a project phone number and its sender pool.

        Use [List number group
        memberships](https://signalwire.com/docs/apis/rest/number-groups/list-number-group-memberships)
        to discover memberships for a group.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the number group membership.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            Response containing a single number group membership.
        """
        return cast(
            "NumberGroupMembershipResponse",
            self._http.get(
                f"/api/relay/rest/number_group_memberships/{id}",
                params=params or None,
                request_options=request_options,
            ),
        )

    def delete_membership(
        self, id: str, *, request_options: RequestOptions | None = None
    ) -> dict[str, Any]:
        """Deletes one Number Group Membership by membership ID, removing the phone number from that pool.

        This does not release the phone number from the project or delete the Number
        Group.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the number group membership.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The decoded JSON response (an empty dict when the server sends no body).
        """
        return cast(
            "dict[str, Any]",
            self._http.delete(
                f"/api/relay/rest/number_group_memberships/{id}",
                request_options=request_options,
            ),
        )


class PhoneNumbers(
    CrudResource[
        "PhoneNumberListResponse",
        "PhoneNumberResponse",
        "PurchasePhoneNumberRequest",
        "UpdatePhoneNumberRequest",
    ]
):
    """Typed resource for ``/phone_numbers`` (generated).

    Bound to ``/api/relay/rest/phone_numbers``; construct it as ``PhoneNumbers(http)``
    with the client's HTTP transport.
    """

    _update_method = "PUT"

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/relay/rest/phone_numbers")

    @_required_via_extras("number")
    def create(  # type: ignore[override]
        self,
        *,
        number: str,
        number_type: Literal["local", "tollfree"] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> PhoneNumberResponse:
        """Purchases one available phone number and adds it to the project.

        Search first with [Search phone
        numbers](https://signalwire.com/docs/apis/rest/phone-numbers/search-available-phone-numbers),
        then pass the selected E.164 number here. Use [Import phone
        number](https://signalwire.com/docs/apis/rest/phone-numbers/create-imported-phone-number)
        when the number remains hosted elsewhere.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            number: The phone number in E164 format.
            number_type: The kind of number being purchased. Overridden to tollfree when
                the number is toll-free.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single phone number.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {"number": number, "number_type": number_type}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "PhoneNumberResponse",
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
        call_handler: PhoneNumberCallHandlerRequest | None = None,
        call_receive_mode: Literal["voice", "fax"] | None = None,
        call_request_url: str | None = None,
        call_request_method: Literal["GET", "POST"] | None = None,
        call_fallback_url: str | None = None,
        call_fallback_method: Literal["GET", "POST"] | None = None,
        call_status_callback_url: str | None = None,
        call_status_callback_method: Literal["GET", "POST"] | None = None,
        call_laml_application_id: str | None = None,
        call_dialogflow_agent_id: str | None = None,
        call_relay_topic: str | None = None,
        call_relay_topic_status_callback_url: str | None = None,
        call_relay_script_url: str | None = None,
        call_relay_script_url_method: str | None = None,
        call_relay_context: str | None = None,
        call_relay_context_status_callback_url: str | None = None,
        call_relay_application: str | None = None,
        call_relay_connector_id: str | None = None,
        call_sip_endpoint_id: str | None = None,
        call_verto_resource: str | None = None,
        call_video_room_id: uuid | None = None,
        call_ai_agent_id: uuid | None = None,
        call_flow_id: uuid | None = None,
        call_flow_version: Literal["working_copy", "current_deployed"] | None = None,
        message_handler: PhoneNumberMessageHandler | None = None,
        message_request_url: str | None = None,
        message_request_method: Literal["GET", "POST"] | None = None,
        message_fallback_url: str | None = None,
        message_fallback_method: Literal["GET", "POST"] | None = None,
        message_laml_application_id: str | None = None,
        message_relay_topic: str | None = None,
        message_relay_context: str | None = None,
        message_relay_application: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> PhoneNumberResponse:
        """Changes how a project-owned phone number is identified or routes inbound calls and messages.

        Use [Assign Resource to phone
        route](https://signalwire.com/docs/apis/rest/phone-routes/assign-resource-phone-route)
        when assigning an existing Fabric resource as the handler.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the phone number.
            name: The friendly name for the phone number.
            call_handler: The call handler for the phone number.
            call_receive_mode: The call receive mode for the phone number.
            call_request_url: The call request URL for the phone number.
            call_request_method: The call request method for the phone number.
            call_fallback_url: The call fallback URL for the phone number.
            call_fallback_method: The call fallback method for the phone number.
            call_status_callback_url: The call status callback URL for the phone number.
            call_status_callback_method: The call status callback method for the phone
                number.
            call_laml_application_id: The ID of the LaML Application to use when using
                the laml_application call handler.
            call_dialogflow_agent_id: The ID of the Dialogflow Agent to start when using
                the dialogflow call handler.
            call_relay_topic: A string representing the Relay topic to forward incoming
                calls to.
            call_relay_topic_status_callback_url: A string representing a URL to send
                status change messages to when call_handler is set to relay_topic.
            call_relay_script_url: The URL to make a request to when using the
                relay_script call handler.
            call_relay_script_url_method: The HTTP method used to fetch
                call_relay_script_url. Must be POST when call_handler is relay_script.
            call_relay_context: This handler type is deprecated. Please use
                call_relay_application or call_relay_topic instead. Deprecated.
            call_relay_context_status_callback_url: This property is deprecated. Please
                use call_relay_topic_status_callback_url instead. Deprecated.
            call_relay_application: A string representing the Relay Application to
                forward incoming calls to.
            call_relay_connector_id: The ID of the Relay Connector to use when using the
                relay_connector call handler.
            call_sip_endpoint_id: The ID of the SIP Endpoint to use when using the
                relay_sip_endpoint call handler.
            call_verto_resource: The Verto resource to use when using the
                relay_verto_endpoint call handler.
            call_video_room_id: The ID of the Video Room to forward incoming calls to
                when using the video_room call handler.
            call_ai_agent_id: The ID of the AI Agent to forward incoming calls to when
                using the ai_agent call handler.
            call_flow_id: The ID of the Call Flow to forward incoming calls to when
                using the call_flow call handler.
            call_flow_version: The Call Flow version to use when using the call_flow
                call handler.
            message_handler: The message handler for the phone number.
            message_request_url: The message request URL for the phone number.
            message_request_method: The message request method for the phone number.
            message_fallback_url: The message fallback URL for the phone number.
            message_fallback_method: The message fallback method for the phone number.
            message_laml_application_id: The ID of the LaML Application to use for
                messages.
            message_relay_topic: A string representing the Relay topic to forward
                incoming messages to.
            message_relay_context: This handler type is deprecated. Please use
                message_relay_application or message_relay_topic instead. Deprecated.
            message_relay_application: A string representing the Relay Application to
                forward incoming messages to.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single phone number.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "name": name,
                "call_handler": call_handler,
                "call_receive_mode": call_receive_mode,
                "call_request_url": call_request_url,
                "call_request_method": call_request_method,
                "call_fallback_url": call_fallback_url,
                "call_fallback_method": call_fallback_method,
                "call_status_callback_url": call_status_callback_url,
                "call_status_callback_method": call_status_callback_method,
                "call_laml_application_id": call_laml_application_id,
                "call_dialogflow_agent_id": call_dialogflow_agent_id,
                "call_relay_topic": call_relay_topic,
                "call_relay_topic_status_callback_url": call_relay_topic_status_callback_url,
                "call_relay_script_url": call_relay_script_url,
                "call_relay_script_url_method": call_relay_script_url_method,
                "call_relay_context": call_relay_context,
                "call_relay_context_status_callback_url": call_relay_context_status_callback_url,
                "call_relay_application": call_relay_application,
                "call_relay_connector_id": call_relay_connector_id,
                "call_sip_endpoint_id": call_sip_endpoint_id,
                "call_verto_resource": call_verto_resource,
                "call_video_room_id": call_video_room_id,
                "call_ai_agent_id": call_ai_agent_id,
                "call_flow_id": call_flow_id,
                "call_flow_version": call_flow_version,
                "message_handler": message_handler,
                "message_request_url": message_request_url,
                "message_request_method": message_request_method,
                "message_fallback_url": message_fallback_url,
                "message_fallback_method": message_fallback_method,
                "message_laml_application_id": message_laml_application_id,
                "message_relay_topic": message_relay_topic,
                "message_relay_context": message_relay_context,
                "message_relay_application": message_relay_application,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "PhoneNumberResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )

    def search(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> AvailablePhoneNumbersResponse:
        """Searches SignalWire's available inventory for local or toll-free phone numbers.

        Search results are candidates, not numbers your project owns; pass a selected
        result to [Purchase phone
        number](https://signalwire.com/docs/apis/rest/phone-numbers/purchase-phone-number).
        Use [List phone
        numbers](https://signalwire.com/docs/apis/rest/phone-numbers/list-phone-numbers)
        for owned numbers.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``areacode``: An areacode to search within.
                - ``number_type``: Search for either local or toll-free numbers.
                  Defaults to local.
                - ``starts_with``: A string of 3 to 7 digits that should be used as the
                  start of a number. Cannot be used in combination with contains or
                  ends_with.
                - ``contains``: A string of 3 to 7 digits that should appear somewhere
                  in the number. Cannot be used in combination with starts_with or
                  ends_with.
                - ``ends_with``: A string of 3 to 7 digits that should be used as the
                  end of a number. Cannot be used in combination with starts_with or
                  contains.
                - ``max_results``: The maximum number of matches to return. Upper limit
                  of 100. Defaults to 50.
                - ``region``: A region or state to search within. Must be an ISO 3166-2
                  alpha-2 code, i.e. TX for Texas. Cannot be used in combination with
                  areacode.
                - ``city``: A specific City to search within. Must be used in
                  combination with region. Cannot be used in combination with areacode,
                  starts_with, contains, or ends_with.

        Returns:
            Response containing available phone numbers for purchase.
        """
        return cast(
            "AvailablePhoneNumbersResponse",
            self._http.get(
                self._path("search"),
                params=params or None,
                request_options=request_options,
            ),
        )

    @_required_via_extras("e911_address_id")
    def assign_e911_address(
        self,
        id: str,
        *,
        e911_address_id: uuid,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> PhoneNumberResponse:
        """Assigns a validated E911 address to the phone number and begins provisioning at the carrier.

        The number's `e911_status` becomes `pending`; it moves to `active`
        asynchronously once the carrier confirms. The address is re-validated at the
        carrier and must be valid.

        Use this operation after [Create E911
        address](https://signalwire.com/docs/apis/rest/e-911-addresses/create-address)
        when emergency calls from the number must present that physical service
        location. Resource addresses and SIP Addresses are routing handles and cannot be
        assigned for E911.

        The address `label` is sent to the carrier as the caller name presented to the
        dispatcher. The emergency network limits that field to 32 characters, so a
        longer label is truncated to the first 32 characters. Truncation never affects
        the street address used to route the call, and does not cause the assignment to
        fail.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the phone number.
            e911_address_id: The ID of a validated E911 address in the same project to
                assign to this phone number.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single phone number.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {"e911_address_id": e911_address_id}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "PhoneNumberResponse",
            self._http.post(
                self._path(id, "e911_address"),
                body=body,
                request_options=request_options,
            ),
        )

    def remove_e911_address(
        self, id: str, *, request_options: RequestOptions | None = None
    ) -> PhoneNumberResponse:
        """Removes the E911 address from the phone number and begins deprovisioning at the carrier.

        Only allowed while the number is `active`. The `e911_status` becomes
        `pending_removal`; the address remains associated until the carrier confirms
        removal.

        Use this operation to stop emergency-service provisioning for the number without
        deleting the reusable E911 address or releasing the phone number.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the phone number.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            Response containing a single phone number.
        """
        return cast(
            "PhoneNumberResponse",
            self._http.delete(
                self._path(id, "e911_address"), request_options=request_options
            ),
        )

    def get_cnam(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> PhoneNumberCnamResponse:
        """Retrieves the most recent caller ID name request for a phone number in your project, including its current review status.

        After [Request a caller ID
        name](https://signalwire.com/docs/apis/rest/caller-id-name/request-caller-id-name),
        poll this operation until `status` is `approved`, `rejected`, or `failed`.

        The response's `name` is the requested name. It can differ from the name call
        recipients currently see while the request is `pending` or `in_review`, or after
        it is `rejected` or `failed`. To retrieve the caller ID name currently applied
        at the carrier, read `cnam` on the phone number with [Get phone
        number](https://signalwire.com/docs/apis/rest/phone-numbers/retrieve-phone-number).

        Returns `404` when the phone number is not in your project or has never had a
        caller ID name requested.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the phone number.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            Details and review status returned for a caller ID name request.
        """
        return cast(
            "PhoneNumberCnamResponse",
            self._http.get(
                self._path(id, "cnam"),
                params=params or None,
                request_options=request_options,
            ),
        )

    @_required_via_extras("name")
    def request_cnam(
        self,
        id: str,
        *,
        name: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> PhoneNumberCnamResponse:
        """Requests the caller ID name displayed alongside a project-owned phone number on outbound calls.

        Caller ID name is available only for numbers whose carrier offers it. This
        operation sets the outbound name for your own number; to retrieve the name
        published for another number, use [Look up phone
        number](https://signalwire.com/docs/apis/rest/phone-number-lookup/lookup-phone-number)
        with `include=cnam`.

        A `201` means SignalWire accepted the request, not necessarily that call
        recipients see the name yet. A new name, or one previously `rejected` or
        `failed`, returns with `status` set to `pending` and is queued for compliance
        review. Poll [Get the caller ID
        name](https://signalwire.com/docs/apis/rest/caller-id-name/retrieve-caller-id-name)
        until `status` is `approved`, `rejected`, or `failed`.

        Re-requesting a name already `approved` for this phone number returns the
        existing request with `201` and `status` still `approved`. SignalWire re-applies
        that name at the carrier without another compliance review.

        A phone number can have only one request awaiting a decision. Submitting a
        different name supersedes any earlier request with a `pending` or `in_review`
        status.

        SignalWire normalizes `name` before validating it, so apply the length and
        character rules to the normalized form described on that field. When the phone
        number's carrier does not offer caller ID name, the operation returns `422` with
        an item in `errors` whose `detail` is `Caller ID name isn't available for this
        number.` Other `422` responses mean `name` was blank or the normalized name did
        not meet those rules.

        Returns `404` when the phone number is not in your project.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the phone number.
            name: The caller ID name you want displayed on outbound calls. SignalWire
                normalizes the value before validating and storing it: control
                characters are removed, leading and trailing whitespace is trimmed, runs
                of whitespace collapse to single spaces, and letters are converted to
                upper case. For example, `Acme Plumbing` is stored as `ACME PLUMBING`.

                The normalized name must be 15 characters or fewer, start with a letter
                or digit, and contain only letters, digits, spaces, and `&`, `'`, `.`,
                `,`, and `-`. Because these rules apply after normalization, surrounding
                or repeated whitespace does not count against the limit.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Details and review status returned for a caller ID name request.
        """
        body: dict[str, Any] = {
            k: v for k, v in {"name": name}.items() if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "PhoneNumberCnamResponse",
            self._http.post(
                self._path(id, "cnam"), body=body, request_options=request_options
            ),
        )

    def clear_cnam(
        self, id: str, *, request_options: RequestOptions | None = None
    ) -> dict[str, Any]:
        """Queues removal of the caller ID name from a phone number in your project.

        A `204` means SignalWire accepted the request; the applied name remains
        available as `cnam` on the phone number until the carrier confirms the removal.
        After confirmation, `cnam` becomes `null` and SignalWire cancels any request
        still `pending` or `in_review`.

        SignalWire first checks whether the phone number's carrier offers caller ID
        name. If it does not, the operation returns `422` with an item in `errors` whose
        `detail` is `Caller ID name isn't available for this number.` For a supported
        phone number, there must be an applied name or a request awaiting a decision;
        otherwise the operation returns `422` because there is nothing to clear.

        Returns `404` when the phone number is not in your project.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the phone number.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The decoded JSON response (an empty dict when the server sends no body).
        """
        return cast(
            "dict[str, Any]",
            self._http.delete(self._path(id, "cnam"), request_options=request_options),
        )

    def set_swml_webhook(
        self,
        resource_id: str,
        url: str,
        *,
        request_options: RequestOptions | None = None,
        **extra: Any,
    ) -> PhoneNumberResponse:
        """Route calls on this resource to the ``relay_script`` handler.

        Convenience wrapper around ``update()``: sets ``call_handler`` to
        ``relay_script`` and maps the arguments below onto the matching request fields.

        Args:
            resource_id: The ID of the resource to update.
            url: The URL to make a request to when using the relay_script call handler.
                Sets ``call_relay_script_url``.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **extra: Further fields forwarded to ``update()`` alongside the handler
                settings.

        Returns:
            Response containing a single phone number.
        """
        body: dict[str, Any] = {"call_handler": "relay_script"}
        body["call_relay_script_url"] = url
        body.update(extra)
        return self.update(resource_id, request_options=request_options, **body)

    def set_cxml_webhook(
        self,
        resource_id: str,
        url: str,
        fallback_url: str | None = None,
        status_callback_url: str | None = None,
        *,
        request_options: RequestOptions | None = None,
        **extra: Any,
    ) -> PhoneNumberResponse:
        """Route calls on this resource to the ``laml_webhooks`` handler.

        Convenience wrapper around ``update()``: sets ``call_handler`` to
        ``laml_webhooks`` and maps the arguments below onto the matching request fields.

        Args:
            resource_id: The ID of the resource to update.
            url: The call request URL for the phone number. Sets ``call_request_url``.
            fallback_url: The call fallback URL for the phone number. Sets
                ``call_fallback_url``.
            status_callback_url: The call status callback URL for the phone number. Sets
                ``call_status_callback_url``.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **extra: Further fields forwarded to ``update()`` alongside the handler
                settings.

        Returns:
            Response containing a single phone number.
        """
        body: dict[str, Any] = {"call_handler": "laml_webhooks"}
        body["call_request_url"] = url
        if fallback_url is not None:
            body["call_fallback_url"] = fallback_url
        if status_callback_url is not None:
            body["call_status_callback_url"] = status_callback_url
        body.update(extra)
        return self.update(resource_id, request_options=request_options, **body)

    def set_cxml_application(
        self,
        resource_id: str,
        application_id: str,
        *,
        request_options: RequestOptions | None = None,
        **extra: Any,
    ) -> PhoneNumberResponse:
        """Route calls on this resource to the ``laml_application`` handler.

        Convenience wrapper around ``update()``: sets ``call_handler`` to
        ``laml_application`` and maps the arguments below onto the matching request
        fields.

        Args:
            resource_id: The ID of the resource to update.
            application_id: The ID of the LaML Application to use when using the
                laml_application call handler. Sets ``call_laml_application_id``.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **extra: Further fields forwarded to ``update()`` alongside the handler
                settings.

        Returns:
            Response containing a single phone number.
        """
        body: dict[str, Any] = {"call_handler": "laml_application"}
        body["call_laml_application_id"] = application_id
        body.update(extra)
        return self.update(resource_id, request_options=request_options, **body)

    def set_ai_agent(
        self,
        resource_id: str,
        agent_id: uuid,
        *,
        request_options: RequestOptions | None = None,
        **extra: Any,
    ) -> PhoneNumberResponse:
        """Route calls on this resource to the ``ai_agent`` handler.

        Convenience wrapper around ``update()``: sets ``call_handler`` to ``ai_agent``
        and maps the arguments below onto the matching request fields.

        Args:
            resource_id: The ID of the resource to update.
            agent_id: The ID of the AI Agent to forward incoming calls to when using the
                ai_agent call handler. Sets ``call_ai_agent_id``.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **extra: Further fields forwarded to ``update()`` alongside the handler
                settings.

        Returns:
            Response containing a single phone number.
        """
        body: dict[str, Any] = {"call_handler": "ai_agent"}
        body["call_ai_agent_id"] = agent_id
        body.update(extra)
        return self.update(resource_id, request_options=request_options, **body)

    def set_call_flow(
        self,
        resource_id: str,
        flow_id: uuid,
        version: Literal["working_copy", "current_deployed"] | None = None,
        *,
        request_options: RequestOptions | None = None,
        **extra: Any,
    ) -> PhoneNumberResponse:
        """Route calls on this resource to the ``call_flow`` handler.

        Convenience wrapper around ``update()``: sets ``call_handler`` to ``call_flow``
        and maps the arguments below onto the matching request fields.

        Args:
            resource_id: The ID of the resource to update.
            flow_id: The ID of the Call Flow to forward incoming calls to when using the
                call_flow call handler. Sets ``call_flow_id``.
            version: The Call Flow version to use when using the call_flow call handler.
                Sets ``call_flow_version``.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **extra: Further fields forwarded to ``update()`` alongside the handler
                settings.

        Returns:
            Response containing a single phone number.
        """
        body: dict[str, Any] = {"call_handler": "call_flow"}
        body["call_flow_id"] = flow_id
        if version is not None:
            body["call_flow_version"] = version
        body.update(extra)
        return self.update(resource_id, request_options=request_options, **body)

    def set_relay_application(
        self,
        resource_id: str,
        name: str,
        *,
        request_options: RequestOptions | None = None,
        **extra: Any,
    ) -> PhoneNumberResponse:
        """Route calls on this resource to the ``relay_application`` handler.

        Convenience wrapper around ``update()``: sets ``call_handler`` to
        ``relay_application`` and maps the arguments below onto the matching request
        fields.

        Args:
            resource_id: The ID of the resource to update.
            name: A string representing the Relay Application to forward incoming calls
                to. Sets ``call_relay_application``.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **extra: Further fields forwarded to ``update()`` alongside the handler
                settings.

        Returns:
            Response containing a single phone number.
        """
        body: dict[str, Any] = {"call_handler": "relay_application"}
        body["call_relay_application"] = name
        body.update(extra)
        return self.update(resource_id, request_options=request_options, **body)

    def set_relay_topic(
        self,
        resource_id: str,
        topic: str,
        status_callback_url: str | None = None,
        *,
        request_options: RequestOptions | None = None,
        **extra: Any,
    ) -> PhoneNumberResponse:
        """Route calls on this resource to the ``relay_topic`` handler.

        Convenience wrapper around ``update()``: sets ``call_handler`` to
        ``relay_topic`` and maps the arguments below onto the matching request fields.

        Args:
            resource_id: The ID of the resource to update.
            topic: A string representing the Relay topic to forward incoming calls to.
                Sets ``call_relay_topic``.
            status_callback_url: A string representing a URL to send status change
                messages to when call_handler is set to relay_topic. Sets
                ``call_relay_topic_status_callback_url``.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **extra: Further fields forwarded to ``update()`` alongside the handler
                settings.

        Returns:
            Response containing a single phone number.
        """
        body: dict[str, Any] = {"call_handler": "relay_topic"}
        body["call_relay_topic"] = topic
        if status_callback_url is not None:
            body["call_relay_topic_status_callback_url"] = status_callback_url
        body.update(extra)
        return self.update(resource_id, request_options=request_options, **body)


class Queues(
    CrudResource[
        "QueueListResponse", "QueueResponse", "CreateQueueRequest", "UpdateQueueRequest"
    ]
):
    """Typed resource for ``/queues`` (generated).

    Bound to ``/api/relay/rest/queues``; construct it as ``Queues(http)`` with the
    client's HTTP transport.
    """

    _update_method = "PUT"

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/relay/rest/queues")

    @_required_via_extras("name")
    def create(  # type: ignore[override]
        self,
        *,
        name: str,
        max_size: int | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> QueueResponse:
        """Creates a voice call queue in the project for calls that need to wait for later handling.

        Queue names must be unique among active queues; a deleted queue's name can be
        reused. The call workflow is responsible for placing callers into the queue.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            name: The name of the queue.
            max_size: The maximum number of callers allowed in the queue.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single queue.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {"name": name, "max_size": max_size}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "QueueResponse",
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
        max_size: int | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> QueueResponse:
        """Changes how a project voice queue is identified or how many callers it can hold.

        A new name must remain unique among the project's active queues. Queue-member
        positions and wait times are read through the Queue Members endpoints.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the queue.
            name: The name of the queue.
            max_size: The maximum number of callers allowed in the queue.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single queue.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {"name": name, "max_size": max_size}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "QueueResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )

    def list_members(
        self,
        queue_id: str,
        *,
        request_options: RequestOptions | None = None,
        **params: Any,
    ) -> QueueMemberListResponse:
        """Lists the calls currently waiting in one voice queue.

        Use it to monitor the queue and decide which caller to handle next; use [List
        queues](https://signalwire.com/docs/apis/rest/queues/list-queues) to find
        queues.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            queue_id: Unique ID of the queue.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``page_number``: The page number to retrieve (0-indexed).
                - ``page_size``: The number of items per page (1-1000).
                - ``page_token``: Token for cursor-based pagination. Required when
                  page_number > 0.

        Returns:
            Response containing a list of queue members.
        """
        return cast(
            "QueueMemberListResponse",
            self._http.get(
                self._path(queue_id, "members"),
                params=params or None,
                request_options=request_options,
            ),
        )

    def get_next_member(
        self,
        queue_id: str,
        *,
        request_options: RequestOptions | None = None,
        **params: Any,
    ) -> QueueMemberResponse:
        """Retrieves the call at the front of one voice queue without removing it.

        Use it to inspect which waiting caller would be handled next; use [Get queue
        member](https://signalwire.com/docs/apis/rest/queue-members/retrieve-queue-member)
        for a specific member ID. This read does not dequeue or redirect the call.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            queue_id: Unique ID of the queue.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            Response containing a single queue member.
        """
        return cast(
            "QueueMemberResponse",
            self._http.get(
                self._path(queue_id, "members", "next"),
                params=params or None,
                request_options=request_options,
            ),
        )

    def get_member(
        self,
        queue_id: str,
        id: str,
        *,
        request_options: RequestOptions | None = None,
        **params: Any,
    ) -> QueueMemberResponse:
        """Retrieves one call that is waiting in a voice queue.

        Use [List queue
        members](https://signalwire.com/docs/apis/rest/queue-members/list-queue-members)
        to find waiting calls or [Get next queue
        member](https://signalwire.com/docs/apis/rest/queue-members/retrieve-next-queue-member)
        to inspect the caller at the front of the queue.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            queue_id: Unique ID of the queue.
            id: The unique identifier (ID) of the queue member.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            Response containing a single queue member.
        """
        return cast(
            "QueueMemberResponse",
            self._http.get(
                self._path(queue_id, "members", id),
                params=params or None,
                request_options=request_options,
            ),
        )


class Recordings(BaseResource):
    """Typed resource for ``/recordings`` (generated).

    Bound to ``/api/relay/rest/recordings``; construct it as ``Recordings(http)`` with
    the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/relay/rest/recordings")

    def list(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> RecordingListResponse:
        """Returns the project's voice call recordings for later review or cleanup.

        Use it to browse recordings across calls; use [Get
        recording](https://signalwire.com/docs/apis/rest/recordings/get-call-recording)
        when you already have the recording ID. [Room
        Recordings](https://signalwire.com/docs/apis/rest/video/room-recordings/list-room-recordings)
        contain video-room media.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``page_number``: The page number to retrieve (0-indexed).
                - ``page_size``: The number of items per page (1-1000).
                - ``page_token``: Token for cursor-based pagination. Required when
                  page_number > 0.

        Returns:
            Response containing a list of recordings.
        """
        return cast(
            "RecordingListResponse",
            self._http.get(
                self._base_path, params=params or None, request_options=request_options
            ),
        )

    def get(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> Recording:
        """Retrieves one voice call recording by ID.

        Use it after listing recordings or when a call event saved the recording
        identifier. Use [Get room
        recording](https://signalwire.com/docs/apis/rest/video/room-recordings/get-room-recording)
        for video-room media.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the recording.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            Recording model.
        """
        return cast(
            "Recording",
            self._http.get(
                self._path(id), params=params or None, request_options=request_options
            ),
        )

    def delete(
        self, id: str, *, request_options: RequestOptions | None = None
    ) -> dict[str, Any]:
        """Permanently deletes one voice call recording by ID.

        Use it to remove voice media that is no longer needed; Video Room recordings
        have a separate delete operation.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the recording.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The decoded JSON response (an empty dict when the server sends no body).
        """
        return cast(
            "dict[str, Any]",
            self._http.delete(self._path(id), request_options=request_options),
        )

    def download(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> str:
        """Return the URL this endpoint redirects to.

        The ``Location`` of its redirect, returned without following it or downloading
        anything; fetch it with any HTTP client. Raises :class:`SignalWireRestError` for
        an error status.

        Redirects to a short-lived presigned URL of the recording's audio as MP3. The
        SDKs return that URL (the `Location` of the 302) rather than following it.

        Args:
            id: Unique ID of the recording.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            The redirect target URL (the response's ``Location`` header).
        """
        return self._http.get_redirect_location(
            self._path(f"{id}.mp3"),
            params=params or None,
            request_options=request_options,
        )


class RegistryBrands(BaseResource):
    """Typed resource for ``/registry/beta/brands`` (generated).

    Bound to ``/api/relay/rest/registry/beta/brands``; construct it as
    ``RegistryBrands(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/relay/rest/registry/beta/brands")

    def list(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> BrandListResponse:
        """Lists the project's US 10-digit long code (10DLC) brand registrations.

        Each brand represents the business identity that must be registered before its
        messaging use cases can become campaigns. Use [Get
        brand](https://signalwire.com/docs/apis/rest/campaign-registry/brands/retrieve-brand)
        when you already have the brand ID.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Messaging_ and _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``filter_name``: The name given to the brand. Will return all Brands
                  containing this value as a substring.
                - ``filter_state``: The state of the brand in the registration process,
                  such as pending or complete. Will return all Brands with this value.
                - ``page_number``: The page number to retrieve (0-indexed).
                - ``page_size``: The number of items per page (1-1000).
                - ``page_token``: Token for cursor-based pagination. Required when
                  page_number > 0.

        Returns:
            Response containing a list of brands.
        """
        return cast(
            "BrandListResponse",
            self._http.get(
                self._base_path, params=params or None, request_options=request_options
            ),
        )

    def create(
        self,
        body: CreateManagedBrandRequest | CreateCspBrandRequest,
        *,
        request_options: RequestOptions | None = None,
    ) -> BrandResponse:
        """Submits a business identity for US 10-digit long code (10DLC) brand registration, or imports an approved self-registered Campaign Service Provider brand.

        Use it as the first Campaign Registry step before [Create
        campaign](https://signalwire.com/docs/apis/rest/campaign-registry/campaigns/create-campaign);
        creating a project or phone number does not register a 10DLC brand.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Messaging_ and _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            body: The request body, one of: ``CreateManagedBrandRequest``,
                ``CreateCspBrandRequest``.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            Response containing a single brand.
        """
        return cast(
            "BrandResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def get(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> BrandResponse:
        """Retrieves one US 10-digit long code (10DLC) brand registration by ID so you can check its business identity and registration progress.

        Use [List
        brands](https://signalwire.com/docs/apis/rest/campaign-registry/brands/list-brands)
        to discover IDs or [List
        campaigns](https://signalwire.com/docs/apis/rest/campaign-registry/campaigns/list-campaigns)
        for messaging use cases registered under the brand.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Messaging_ and _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the brand.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            Response containing a single brand.
        """
        return cast(
            "BrandResponse",
            self._http.get(
                self._path(id), params=params or None, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        *,
        name: str | None = None,
        company_name: str | None = None,
        contact_email: str | None = None,
        contact_phone: str | None = None,
        ein_issuing_country: str | None = None,
        legal_entity_type: LegalEntityType | None = None,
        ein: str | None = None,
        company_vertical: CompanyVertical | None = None,
        company_website: str | None = None,
        company_address: str | None = None,
        csp_brand_reference: str | None = None,
        status_callback_url: str | None = None,
        signalwire_contact_emails: builtins.list[str] | str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> BrandResponse:
        """Changes the fields of an existing US 10-digit long code (10DLC) brand by ID.

        Fields you omit keep their current values. A brand's details can only be changed
        while it is in the `unverified` state: on a `pending` or `completed` brand, only
        `signalwire_contact_emails` can change, and a request that touches any other
        field is rejected with `invalid_state`.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Messaging_ and _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the brand.
            name: Brand/Marketing/DBA name of the business.
            company_name: The legal name of the business.
            contact_email: A company contact email for this brand.
            contact_phone: A contact phone number for this brand.
            ein_issuing_country: Country of registration.
            legal_entity_type: What type of legal entity is the organization?
            ein: Company EIN Number/Tax ID.
            company_vertical: An optional Vertical for the brand.
            company_website: Link to the company website.
            company_address: Full company address.
            csp_brand_reference: The approved Brand ID from TCR, for self-registered CSP
                brands.
            status_callback_url: Specify a URL to receive webhook notifications when
                your brand's state changes. See the [10DLC status
                callback](https://signalwire.com/docs/apis/rest/webhooks/ten-dlc-status-callback)
                docs for the webhook payload.
            signalwire_contact_emails: Email addresses SignalWire uses for registration
                correspondence about this brand and its campaigns. Omit the field to
                keep the current list. Send an empty list to remove the addresses, after
                which correspondence goes to the first administrator on the account.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single brand.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "name": name,
                "company_name": company_name,
                "contact_email": contact_email,
                "contact_phone": contact_phone,
                "ein_issuing_country": ein_issuing_country,
                "legal_entity_type": legal_entity_type,
                "ein": ein,
                "company_vertical": company_vertical,
                "company_website": company_website,
                "company_address": company_address,
                "csp_brand_reference": csp_brand_reference,
                "status_callback_url": status_callback_url,
                "signalwire_contact_emails": signalwire_contact_emails,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "BrandResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )

    def list_campaigns(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> CampaignListResponse:
        """Lists the US 10-digit long code (10DLC) messaging campaigns registered under one brand.

        Each campaign represents an approved messaging use case to which project phone
        numbers can be assigned. Use [Get
        campaign](https://signalwire.com/docs/apis/rest/campaign-registry/campaigns/retrieve-campaign)
        when you already have a campaign ID.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Messaging_ and _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the brand.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``filter_name``: The name given to the campaign. Will return all
                  Campaigns containing this value as a substring.
                - ``filter_state``: The state of the campaign in the registration
                  process, such as pending or complete. Will return all campaigns with
                  this value.
                - ``page_number``: The page number to retrieve (0-indexed).
                - ``page_size``: The number of items per page (1-1000).
                - ``page_token``: Token for cursor-based pagination. Required when
                  page_number > 0.

        Returns:
            Response containing a list of campaigns.
        """
        return cast(
            "CampaignListResponse",
            self._http.get(
                self._path(id, "campaigns"),
                params=params or None,
                request_options=request_options,
            ),
        )

    def create_campaign(
        self,
        id: str,
        body: CreateManagedCampaignRequest | CreatePartnerCampaignRequest,
        *,
        request_options: RequestOptions | None = None,
    ) -> CampaignResponse:
        """Submits a US 10-digit long code (10DLC) messaging use case under an existing brand, or imports an approved Campaign Service Provider campaign.

        Use it after brand registration and before assigning phone numbers. Once the
        campaign is ready, use [Create phone number assignment
        order](https://signalwire.com/docs/apis/rest/campaign-registry/phone-number-assignments/create-order)
        to bind project numbers to it.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Messaging_ and _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the brand.
            body: The request body, one of: ``CreateManagedCampaignRequest``,
                ``CreatePartnerCampaignRequest``.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            Response containing a single campaign.
        """
        return cast(
            "CampaignResponse",
            self._http.post(
                self._path(id, "campaigns"), body=body, request_options=request_options
            ),
        )


class RegistryCampaigns(BaseResource):
    """Typed resource for ``/registry/beta/campaigns`` (generated).

    Bound to ``/api/relay/rest/registry/beta/campaigns``; construct it as
    ``RegistryCampaigns(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/relay/rest/registry/beta/campaigns")

    def get(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> CampaignResponse:
        """Retrieves one US 10-digit long code (10DLC) campaign by ID so you can inspect its registered messaging use case and approval progress.

        Use [List
        campaigns](https://signalwire.com/docs/apis/rest/campaign-registry/campaigns/list-campaigns)
        to discover IDs or [List phone number
        assignments](https://signalwire.com/docs/apis/rest/campaign-registry/phone-number-assignments/list-number-assignments)
        for the numbers bound to it.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Messaging_ and _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the campaign.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            Response containing a single campaign.
        """
        return cast(
            "CampaignResponse",
            self._http.get(
                self._path(id), params=params or None, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        *,
        name: str | None = None,
        status_callback_url: str | None = None,
        signalwire_contact_emails: list[str] | str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> CampaignResponse:
        """Changes the editable fields of an existing US 10-digit long code (10DLC) campaign by ID.

        Use it to maintain the campaign registration itself; phone numbers are added
        through [Create phone number assignment
        order](https://signalwire.com/docs/apis/rest/campaign-registry/phone-number-assignments/create-order)
        and removed through the assignment delete operation.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Messaging_ and _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the campaign.
            name: A name for the campaign.
            status_callback_url: Specify a URL to receive webhook notifications when
                your campaign's state changes. See the [10DLC status
                callback](https://signalwire.com/docs/apis/rest/webhooks/ten-dlc-status-callback)
                docs for the webhook payload.
            signalwire_contact_emails: Email addresses SignalWire contacts about this
                campaign, as a list or a comma-separated string.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single campaign.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "name": name,
                "status_callback_url": status_callback_url,
                "signalwire_contact_emails": signalwire_contact_emails,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "CampaignResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )

    def list_numbers(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> AssignedNumberListResponse:
        """Lists the project phone numbers bound to one US 10-digit long code (10DLC) campaign.

        These assignments determine which numbers may send traffic for the registered
        use case. Use [List phone number assignment
        orders](https://signalwire.com/docs/apis/rest/campaign-registry/phone-number-assignments/list-orders)
        to monitor batch requests that create the bindings.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Messaging_ and _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the campaign.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``filter_state``: The state of the assignments in the registration
                  process, such as pending or complete. Will return all assignments with
                  this value.
                - ``page_number``: The page number to retrieve (0-indexed).
                - ``page_size``: The number of items per page (1-1000).
                - ``page_token``: Token for cursor-based pagination. Required when
                  page_number > 0.

        Returns:
            Response containing a list of assigned numbers.
        """
        return cast(
            "AssignedNumberListResponse",
            self._http.get(
                self._path(id, "numbers"),
                params=params or None,
                request_options=request_options,
            ),
        )

    def list_orders(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> OrderListResponse:
        """Lists the batch requests submitted to bind project phone numbers to one US 10-digit long code (10DLC) campaign.

        Use it to monitor assignment processing; use [List phone number
        assignments](https://signalwire.com/docs/apis/rest/campaign-registry/phone-number-assignments/list-number-assignments)
        for the resulting bindings.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Messaging_ and _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the campaign.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``filter_state``: The state of the orders in the registration process,
                  such as pending or processed. Will return all orders with this value.
                - ``page_number``: The page number to retrieve (0-indexed).
                - ``page_size``: The number of items per page (1-1000).
                - ``page_token``: Token for cursor-based pagination. Required when
                  page_number > 0.

        Returns:
            Response containing a list of orders.
        """
        return cast(
            "OrderListResponse",
            self._http.get(
                self._path(id, "orders"),
                params=params or None,
                request_options=request_options,
            ),
        )

    @_required_via_extras("phone_numbers")
    def create_order(
        self,
        id: str,
        *,
        phone_numbers: list[str],
        status_callback_url: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> OrderResponse:
        """Submits a batch request to assign project phone numbers to one US 10-digit long code (10DLC) campaign.

        Use it after the brand and campaign are registered and the numbers are owned by
        the project. Monitor processing with [Get phone number assignment
        order](https://signalwire.com/docs/apis/rest/campaign-registry/phone-number-assignments/retrieve-order).

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Messaging_ and _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the campaign.
            phone_numbers: A list of phone numbers in E164 format.
            status_callback_url: Optional: Specify a URL to receive webhook
                notifications when your number assignment order and the number
                assignments that belong to it change state. See the [10DLC status
                callback](https://signalwire.com/docs/apis/relay-rest/campaign-registry/webhooks/ten-dlc-status-callback)
                docs for the webhook payload.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single order.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "phone_numbers": phone_numbers,
                "status_callback_url": status_callback_url,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "OrderResponse",
            self._http.post(
                self._path(id, "orders"), body=body, request_options=request_options
            ),
        )


class RegistryNumbers(BaseResource):
    """Typed resource for ``/registry/beta/numbers`` (generated).

    Bound to ``/api/relay/rest/registry/beta/numbers``; construct it as
    ``RegistryNumbers(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/relay/rest/registry/beta/numbers")

    def delete(
        self, id: str, *, request_options: RequestOptions | None = None
    ) -> dict[str, Any]:
        """Removes one phone-number assignment from its US 10-digit long code (10DLC) campaign by assignment ID.

        Use it when the number should stop sending traffic for that campaign; this does
        not release the phone number from the project or delete the campaign.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Messaging_ and _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the assigned number.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The decoded JSON response (an empty dict when the server sends no body).
        """
        return cast(
            "dict[str, Any]",
            self._http.delete(self._path(id), request_options=request_options),
        )


class RegistryOrders(BaseResource):
    """Typed resource for ``/registry/beta/orders`` (generated).

    Bound to ``/api/relay/rest/registry/beta/orders``; construct it as
    ``RegistryOrders(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/relay/rest/registry/beta/orders")

    def get(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> OrderResponse:
        """Retrieves one phone-number assignment order by ID so you can monitor a known batch request.

        Use [List phone number assignment
        orders](https://signalwire.com/docs/apis/rest/campaign-registry/phone-number-assignments/list-orders)
        to discover orders for a campaign or list assignments to inspect the resulting
        bindings.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Messaging_ and _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the order.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            Response containing a single order.
        """
        return cast(
            "OrderResponse",
            self._http.get(
                self._path(id), params=params or None, request_options=request_options
            ),
        )


class ShortCodes(BaseResource):
    """Typed resource for ``/short_codes`` (generated).

    Bound to ``/api/relay/rest/short_codes``; construct it as ``ShortCodes(http)`` with
    the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/relay/rest/short_codes")

    def list(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> ShortCodeListResponse:
        """Lists the messaging Short Codes connected to your SignalWire project.

        These leased codes can send and receive high-volume messages through their
        configured handlers. Standard long-code phone numbers are available through
        [List phone
        numbers](https://signalwire.com/docs/apis/rest/phone-numbers/list-phone-numbers).
        Results are sorted by creation date, most recent first.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``filter_name``: Filter by name. Returns all short codes containing
                  this value as a substring.
                - ``filter_number``: Filter by number. Returns all short codes
                  containing this value as a substring.
                - ``page_number``: The page number to retrieve.
                - ``page_size``: The number of results per page.
                - ``page_token``: Token for cursor-based pagination.

        Returns:
            Response containing a list of short codes.
        """
        return cast(
            "ShortCodeListResponse",
            self._http.get(
                self._base_path, params=params or None, request_options=request_options
            ),
        )

    def get(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> ShortCodeResponse:
        """Retrieves one messaging Short Code connected to your SignalWire project.

        Use [List short
        codes](https://signalwire.com/docs/apis/rest/short-codes/list-short-codes) to
        find Short Codes, or [Get phone
        number](https://signalwire.com/docs/apis/rest/phone-numbers/retrieve-phone-number)
        for a standard long code.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the short code.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            Response containing a single short code.
        """
        return cast(
            "ShortCodeResponse",
            self._http.get(
                self._path(id), params=params or None, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        *,
        name: str | None = None,
        message_handler: ShortCodeMessageHandler | None = None,
        message_request_url: str | None = None,
        message_request_method: HttpMethod | None = None,
        message_fallback_url: str | None = None,
        message_fallback_method: HttpMethod | None = None,
        message_laml_application_id: uuid | None = None,
        message_relay_context: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> ShortCodeResponse:
        """Changes how a project Short Code is identified or routes inbound messages.

        It can route incoming traffic to a cXML webhook, cXML Application, or Relay
        handler. Standard project phone numbers use [Update phone
        number](https://signalwire.com/docs/apis/rest/phone-numbers/update-phone-number)
        instead.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the short code.
            name: The name given to the short code. Required on the first update of a
                newly provisioned short code (none is stored yet).
            message_handler: The message handler type for incoming messages. Required on
                the first update of a newly provisioned short code (none is stored yet).
            message_request_url: The URL to send message requests to when using
                laml_webhooks handler.
            message_request_method: The HTTP method to use for message requests.
                Defaults to POST.
            message_fallback_url: The fallback URL for message requests.
            message_fallback_method: The HTTP method to use for fallback requests.
                Defaults to POST.
            message_laml_application_id: The ID of the LāML application to handle
                messages when using laml_application handler.
            message_relay_context: The Relay context to use when using relay_context
                handler.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single short code.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "name": name,
                "message_handler": message_handler,
                "message_request_url": message_request_url,
                "message_request_method": message_request_method,
                "message_fallback_url": message_fallback_url,
                "message_fallback_method": message_fallback_method,
                "message_laml_application_id": message_laml_application_id,
                "message_relay_context": message_relay_context,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "ShortCodeResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )


class SipProfile(BaseResource):
    """Typed resource for ``/sip_profile`` (generated).

    Bound to ``/api/relay/rest/sip_profile``; construct it as ``SipProfile(http)`` with
    the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/relay/rest/sip_profile")

    def get(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> SipProfileResponse:
        """Retrieves the SIP Profile shared across your SignalWire project.

        The profile supplies project-wide defaults to SIP Credentials that use it;
        individual registering devices and external destinations are represented by [SIP
        Credentials](https://signalwire.com/docs/apis/rest/sip-credentials/get-sip-credential)
        and [SIP
        Gateways](https://signalwire.com/docs/apis/rest/sip-gateway/get-sip-gateway).

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            Response containing the SIP profile.
        """
        return cast(
            "SipProfileResponse",
            self._http.get(
                self._base_path, params=params or None, request_options=request_options
            ),
        )

    def update(
        self,
        *,
        domain_identifier: str | None = None,
        default_codecs: list[str] | None = None,
        default_ciphers: list[str] | None = None,
        default_encryption: Literal["required", "optional"] | None = None,
        default_send_as: str | None = None,
        default_outbound_policy: Literal["passthrough", "block-pstn"] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SipProfileResponse:
        """Changes the project-wide defaults that SIP Credentials use for registration, media, security, and outbound calling.

        This updates the project's single SIP Profile; it does not create or update an
        individual [SIP
        Credential](https://signalwire.com/docs/apis/rest/sip-credentials/update-sip-credential)
        or [SIP
        Gateway](https://signalwire.com/docs/apis/rest/sip-gateway/update-sip-gateway).

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            domain_identifier: String representing the domain_identifier portion of the
                profile. Must be unique across your project.
            default_codecs: A list of codecs this profile will support. Currently
                supported values are: OPUS, G722, PCMU, PCMA, VP8, H264.
            default_ciphers: A list of encryption ciphers this profile will support.
                Currently supported values are: AEAD_AES_256_GCM_8,
                AES_256_CM_HMAC_SHA1_80, AES_CM_128_HMAC_SHA1_80,
                AES_256_CM_HMAC_SHA1_32, AES_CM_128_HMAC_SHA1_32.
            default_encryption: A string representing whether connections to an endpoint
                that uses this profile require encryption or if encryption is optional.
                Encryption will always be used if possible. Possible values are required
                or optional.
            default_send_as: The e164 formatted number you wish to set as the
                originating number when dialing PSTN phone numbers from a SIP Endpoint
                that uses this profile. Specify null or an empty string to randomly
                choose a purchased or verified number from within the project.
            default_outbound_policy: The default outbound calling policy for SIP
                endpoints.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing the SIP profile.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "domain_identifier": domain_identifier,
                "default_codecs": default_codecs,
                "default_ciphers": default_ciphers,
                "default_encryption": default_encryption,
                "default_send_as": default_send_as,
                "default_outbound_policy": default_outbound_policy,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SipProfileResponse",
            self._http.put(self._base_path, body=body, request_options=request_options),
        )


class VerifiedCallers(
    CrudResource[
        "VerifiedCallerIDListResponse",
        "VerifiedCallerIDResponse",
        "CreateVerifiedCallerIDRequest",
        "UpdateVerifiedCallerIDRequest",
    ]
):
    """Typed resource for ``/verified_caller_ids`` (generated).

    Bound to ``/api/relay/rest/verified_caller_ids``; construct it as
    ``VerifiedCallers(http)`` with the client's HTTP transport.
    """

    _update_method = "PUT"

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/relay/rest/verified_caller_ids")

    @_required_via_extras("number")
    def create(  # type: ignore[override]
        self,
        *,
        number: str,
        name: str | None = None,
        extension: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> VerifiedCallerIDResponse:
        """Starts verification of an external phone number for use as an outbound caller ID and sends a verification code to that number.

        Use it when presenting a number the project does not own; use a purchased or
        imported project number directly instead. Complete the flow with [Validate
        verification
        code](https://signalwire.com/docs/apis/rest/verified-caller-id/validate-verification-code).

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            number: String representing the phone number for the caller ID. This must be
                a valid, routeable phone number in [E.164
                format](https://en.wikipedia.org/wiki/E.164) that is able to receive a
                voice phone call for verification.
            name: The name portion of the caller ID. If not provided, the default will
                be the formatted number.
            extension: The extension of the phone number for the caller ID. This is only
                used when placing the verification call.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single verified caller ID.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {"number": number, "name": name, "extension": extension}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "VerifiedCallerIDResponse",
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
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> VerifiedCallerIDResponse:
        """Changes the configurable label of an external verified caller-ID record by ID.

        Use it to maintain the record after verification; updating a project-owned phone
        number uses [Update phone
        number](https://signalwire.com/docs/apis/rest/phone-numbers/update-phone-number)
        instead.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the verified caller ID.
            name: The name portion of the caller ID.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single verified caller ID.
        """
        body: dict[str, Any] = {
            k: v for k, v in {"name": name}.items() if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "VerifiedCallerIDResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )

    def redial_verification(
        self, id: str, *, request_options: RequestOptions | None = None
    ) -> VerifiedCallerIDResponse:
        """Places another verification call for a pending external caller-ID record.

        Use it when the original verification call or code was missed, then submit the
        new code through [Validate verification
        code](https://signalwire.com/docs/apis/rest/verified-caller-id/validate-verification-code).

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the verified caller ID.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            Response containing a single verified caller ID.
        """
        return cast(
            "VerifiedCallerIDResponse",
            self._http.post(
                self._path(id, "verification"), request_options=request_options
            ),
        )

    @_required_via_extras("verification_code")
    def submit_verification(
        self,
        id: str,
        *,
        verification_code: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> VerifiedCallerIDResponse:
        """Submits the code received by an external phone number and marks the caller-ID record verified when it matches.

        Use it to finish the flow started by [Create verified caller
        ID](https://signalwire.com/docs/apis/rest/verified-caller-id/create-verified-caller-id);
        purchased project numbers do not use this flow.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the verified caller ID.
            verification_code: The verification code received via call or SMS.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single verified caller ID.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {"verification_code": verification_code}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "VerifiedCallerIDResponse",
            self._http.put(
                self._path(id, "verification"),
                body=body,
                request_options=request_options,
            ),
        )
