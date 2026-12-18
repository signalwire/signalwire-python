# AUTO-GENERATED from porting-sdk/rest-apis/space/openapi.yaml — DO NOT EDIT.
# Regenerate: python3 porting-sdk/scripts/generate_python_rest_types.py
"""Typed ``space`` REST API shapes, generated from the OpenAPI spec.

One ``TypedDict`` per spec schema plus per-operation ``*Request`` / ``*Response``
aliases. Every shape is static-only: at runtime each is a plain ``dict``, so a
differently-shaped server response is returned unchanged and never raises.
"""

from __future__ import annotations
from typing import Literal, TypeAlias, TypedDict


class Space(TypedDict, total=False):
    """The space named by the request subdomain.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        type: The object type. Always `space`.
        id: The unique identifier of the space.
        name: The name of the space.
        subdomain: The subdomain of the space, which is the first label of its URL.
        verified: Whether the space has completed verification. An unverified space
            cannot use this API.
        trial: Whether the space is on a trial.
        created_at: The date and time when the space was created.
        updated_at: The date and time when the space was last updated.
    """

    type: Literal["space"]
    id: str
    name: str
    subdomain: str
    verified: bool
    trial: bool
    created_at: str
    updated_at: str


class SpaceUpdate(TypedDict, total=False):
    """Request body for renaming the space.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        name: The new name of the space. Must not be blank.
    """

    name: str


class GeographicPermission(TypedDict, total=False):
    """The countries the space has selected for international traffic, and the countries it may select.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        type: The object type. Always `geographic_permission`.
        countries: The selected ISO 3166-1 alpha-2 country codes.
        supported_countries: The ISO 3166-1 alpha-2 country codes that may be selected.
    """

    type: Literal["geographic_permission"]
    countries: list[str]
    supported_countries: list[str]


class GeographicPermissionUpdate(TypedDict, total=False):
    """Request body for replacing the selected countries.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        countries: The ISO 3166-1 alpha-2 country codes to select. The array replaces
            the current selection. Codes outside `supported_countries` are dropped, and
            if nothing supported remains the request is rejected with
            `no_supported_countries`.
    """

    countries: list[str]


class BillingProfile(TypedDict, total=False):
    """The billing address and contacts for the space.

    A profile that has never been configured is returned with `null` fields rather than
    a `404`.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        type: The object type. Always `billing_profile`.
        address_line1: The first line of the billing address.
        address_line2: The second line of the billing address.
        address_city: The city of the billing address.
        address_state: The state, province, or region of the billing address.
        address_zip: The postal code of the billing address.
        address_country: The ISO 3166-1 alpha-2 country code of the billing address.
        company_name: The company name that appears on statements.
        contact_name: The name of the billing contact.
        contact_email: The email addresses billing correspondence is sent to.
        contact_phone: The phone number of the billing contact.
        tax_id_number: The tax identification number that appears on statements.
        monthly_invoices: Whether a monthly invoice is issued for the space.
        tax_id_number_required: Whether `tax_id_number` is required when updating the
            profile. `true` on Enterprise spaces.
        monthly_invoices_locked: Whether `monthly_invoices` is locked on. `true` on
            postpay spaces, where monthly invoices cannot be turned off.
    """

    type: Literal["billing_profile"]
    address_line1: str | None
    address_line2: str | None
    address_city: str | None
    address_state: str | None
    address_zip: str | None
    address_country: str | None
    company_name: str | None
    contact_name: str | None
    contact_email: list[str] | None
    contact_phone: str | None
    tax_id_number: str | None
    monthly_invoices: bool
    tax_id_number_required: bool
    monthly_invoices_locked: bool


class BillingProfileUpdate(TypedDict, total=False):
    """Request body for updating the billing profile.

    The update writes the whole profile, so send every field you want to keep.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        address_line1: The first line of the billing address.
        address_line2: The second line of the billing address.
        address_city: The city of the billing address.
        address_state: The state, province, or region of the billing address.
        address_zip: The postal code of the billing address.
        address_country: The ISO 3166-1 alpha-2 country code of the billing address.
        company_name: The company name to show on statements.
        contact_name: The name of the billing contact.
        contact_email: The email addresses to send billing correspondence to. Must be an
            array (`contact_email_must_be_array`) with at least one address
            (`contact_email_missing`), each a valid email address
            (`contact_email_address_invalid`).
        contact_phone: The phone number of the billing contact.
        tax_id_number: The tax identification number to show on statements. Required
            when the profile reports `tax_id_number_required: true`, which is the case
            on Enterprise spaces.
        monthly_invoices: Whether to issue a monthly invoice. On a postpay space this is
            locked on, and `false` is rejected with `monthly_invoices_locked`.
    """

    address_line1: str
    address_line2: str
    address_city: str
    address_state: str
    address_zip: str
    address_country: AddressCountryCode
    company_name: str
    contact_name: str
    contact_email: list[str]
    contact_phone: str
    tax_id_number: str
    monthly_invoices: bool


AddressCountryCode: TypeAlias = "Literal['AD', 'AE', 'AF', 'AG', 'AI', 'AL', 'AM', 'AO', 'AQ', 'AR', 'AS', 'AT', 'AU', 'AW', 'AX', 'AZ', 'BA', 'BB', 'BD', 'BE', 'BF', 'BG', 'BH', 'BI', 'BJ', 'BL', 'BM', 'BN', 'BO', 'BQ', 'BR', 'BS', 'BT', 'BV', 'BW', 'BY', 'BZ', 'CA', 'CC', 'CD', 'CF', 'CG', 'CH', 'CI', 'CK', 'CL', 'CM', 'CN', 'CO', 'CR', 'CU', 'CV', 'CW', 'CX', 'CY', 'CZ', 'DE', 'DJ', 'DK', 'DM', 'DO', 'DZ', 'EC', 'EE', 'EG', 'EH', 'ER', 'ES', 'ET', 'FI', 'FJ', 'FK', 'FM', 'FO', 'FR', 'GA', 'GB', 'GD', 'GE', 'GF', 'GG', 'GH', 'GI', 'GL', 'GM', 'GN', 'GP', 'GQ', 'GR', 'GS', 'GT', 'GU', 'GW', 'GY', 'HK', 'HM', 'HN', 'HR', 'HT', 'HU', 'ID', 'IE', 'IL', 'IM', 'IN', 'IO', 'IQ', 'IR', 'IS', 'IT', 'JE', 'JM', 'JO', 'JP', 'KE', 'KG', 'KH', 'KI', 'KM', 'KN', 'KP', 'KR', 'KW', 'KY', 'KZ', 'LA', 'LB', 'LC', 'LI', 'LK', 'LR', 'LS', 'LT', 'LU', 'LV', 'LY', 'MA', 'MC', 'MD', 'ME', 'MF', 'MG', 'MH', 'MK', 'ML', 'MM', 'MN', 'MO', 'MP', 'MQ', 'MR', 'MS', 'MT', 'MU', 'MV', 'MW', 'MX', 'MY', 'MZ', 'NA', 'NC', 'NE', 'NF', 'NG', 'NI', 'NL', 'NO', 'NP', 'NR', 'NU', 'NZ', 'OM', 'PA', 'PE', 'PF', 'PG', 'PH', 'PK', 'PL', 'PM', 'PN', 'PR', 'PS', 'PT', 'PW', 'PY', 'QA', 'RE', 'RO', 'RS', 'RU', 'RW', 'SA', 'SB', 'SC', 'SD', 'SE', 'SG', 'SH', 'SI', 'SJ', 'SK', 'SL', 'SM', 'SN', 'SO', 'SR', 'SS', 'ST', 'SV', 'SX', 'SY', 'SZ', 'TC', 'TD', 'TF', 'TG', 'TH', 'TJ', 'TK', 'TL', 'TM', 'TN', 'TO', 'TR', 'TT', 'TV', 'TW', 'TZ', 'UA', 'UG', 'UM', 'US', 'UY', 'UZ', 'VA', 'VC', 'VE', 'VG', 'VI', 'VN', 'VU', 'WF', 'WS', 'YE', 'YT', 'ZA', 'ZM', 'ZW']"


class BillingStatementPeriod(TypedDict, total=False):
    """A month a statement is available for.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        type: The object type. Always `billing_statement_period`.
        month: The calendar month the statement covers, as `YYYY-MM`. Statements are
            identified by month, not by an id.
        uri: The path of the statement for this month.
        formats: The formats the statement is available in: `json`, `csv`, and `pdf` for
            a closed month; `json` and `csv` for the current month.
    """

    type: Literal["billing_statement_period"]
    month: str
    uri: str
    formats: list[Literal["json", "csv", "pdf"]]


class BillingStatementPeriodList(TypedDict, total=False):
    """The months a statement is available for, newest first.

    This list is not paged.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        data: The available months, newest first.
    """

    data: list[BillingStatementPeriod]


class BillingStatement(TypedDict, total=False):
    """One month's statement: the totals, company-wide usage by kind, and usage per project.

    Statements are computed on request from the usage reporting pipeline.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        type: The object type. Always `billing_statement`.
        month: The calendar month the statement covers, as `YYYY-MM`.
        summary: The totals for the month.
        usage_by_kind: Company-wide usage broken down by kind.
        projects: Usage per project, each with its own breakdown by kind.
    """

    type: Literal["billing_statement"]
    month: str
    summary: BillingStatementSummary
    usage_by_kind: list[AmountByKind]
    projects: list[ProjectUsage]


class BillingStatementSummary(TypedDict, total=False):
    """The totals for the month.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        usage_in_microdollars: Usage charges in microdollars.
        usage_in_dollars: Usage charges in US dollars.
        carrier_fees_in_microdollars: Carrier fees in microdollars.
        carrier_fees_in_dollars: Carrier fees in US dollars.
        taxes_in_microdollars: Taxes in microdollars.
        taxes_in_dollars: Taxes in US dollars.
        adjustments: The balance adjustments recorded in the month, one entry per
            adjustment kind.
    """

    usage_in_microdollars: int
    usage_in_dollars: float
    carrier_fees_in_microdollars: int
    carrier_fees_in_dollars: float
    taxes_in_microdollars: int
    taxes_in_dollars: float
    adjustments: list[AmountByKind]


class AmountByKind(TypedDict, total=False):
    """An amount for one kind of usage or adjustment, in microdollars (millionths of a US dollar) and again in dollars.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        kind: A stable code for the kind of usage or adjustment.
        description: A description of the kind.
        amount_in_microdollars: The amount in microdollars.
        amount_in_dollars: The same amount in US dollars.
    """

    kind: str
    description: str
    amount_in_microdollars: int
    amount_in_dollars: float


class ProjectUsage(TypedDict, total=False):
    """Usage attributed to one project, with its own breakdown by kind.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        id: The unique identifier of the project.
        name: The name of the project. Can be `null`.
        amount_in_microdollars: The project's total in microdollars.
        amount_in_dollars: The same total in US dollars.
        usage_by_kind: The project's usage broken down by kind.
    """

    id: str
    name: str | None
    amount_in_microdollars: int
    amount_in_dollars: float
    usage_by_kind: list[AmountByKind]


class Usage(TypedDict, total=False):
    """Company-wide usage for a month, in total, by kind, and per project.

    Usage is computed on request from the usage reporting pipeline.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        type: The object type. Always `usage`.
        month: The calendar month the usage covers, as `YYYY-MM`.
        total_in_microdollars: The total usage in microdollars.
        total_in_dollars: The total usage in US dollars.
        usage_by_kind: Company-wide usage broken down by kind.
        projects: Usage per project, each with its own breakdown by kind.
    """

    type: Literal["usage"]
    month: str
    total_in_microdollars: int
    total_in_dollars: float
    usage_by_kind: list[AmountByKind]
    projects: list[ProjectUsage]


class BalanceAdjustment(TypedDict, total=False):
    """A change to the space balance: a top-up, an auto top-up, or a credit or debit applied by SignalWire.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        type: The object type. Always `balance_adjustment`.
        id: The unique identifier of the adjustment.
        kind: The kind of adjustment, for example `balance_top_up`,
            `auto_balance_top_up`, `balance_credit_by_signalwire`,
            `balance_debit_by_signalwire`, `coupon_code_credit`, or
            `sign_up_free_credit`.
        amount_in_microdollars: The signed amount in microdollars. Credits and debits
            carry the sign they were recorded with.
        amount: The same amount in US dollars.
        created_at: The date and time when the adjustment was recorded.
        payment_method_last4: The last four digits of the card that was charged, or
            `null` when the adjustment was not charged to a card.
    """

    type: Literal["balance_adjustment"]
    id: str
    kind: str
    amount_in_microdollars: int
    amount: float
    created_at: str
    payment_method_last4: str | None


class PaymentHistoryList(TypedDict, total=False):
    """A page of balance adjustments.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        links: Pagination links for the list. The `created_after` and `created_before`
            filters are preserved in each link.
        data: The balance adjustments on this page.
    """

    links: SpacePaginationLinks
    data: list[BalanceAdjustment]


class Member(TypedDict, total=False):
    """A membership in the space.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        type: The object type. Always `member`.
        id: The unique identifier of the membership, used in the path of the member
            endpoints.
        email: The member's email address.
        name: The member's name, or `null` when none was given.
        role: The member's role in the space.
        job_title: The member's job title, or `null` when not set.
        activated: Whether the member has accepted the invitation. `false` until the
            invitation is accepted.
        last_logged_in: The date and time the member last signed in, or `null` if they
            never have.
        created_at: The date and time when the membership was created.
        updated_at: The date and time when the membership was last updated.
    """

    type: Literal["member"]
    id: str
    email: str
    name: str
    role: Literal["owner", "admin", "employee", "guest"]
    job_title: Literal["entrepreneur", "product_manager", "developer", "other"] | None
    activated: bool
    last_logged_in: str | None
    created_at: str
    updated_at: str


class MemberList(TypedDict, total=False):
    """A page of members.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        links: Pagination links for the list of members. The `role` filter is preserved
            in each link.
        data: The members on this page.
    """

    links: SpacePaginationLinks
    data: list[Member]


class MemberCreate(TypedDict, total=False):
    """Request body for inviting a member.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        email: The email address to invite. Must be a valid address that does not
            already belong to a member of the space (`already_a_member`).
        role: The role to assign: `admin` or `employee`. `owner` cannot be assigned
            (`invalid_role`).
        name: The member's name.
    """

    email: str
    role: Literal["admin", "employee"]
    name: str


class MemberUpdate(TypedDict, total=False):
    """Request body for updating a member.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        name: The member's name.
        role: The role to assign: `admin` or `employee`. The owner's role cannot be
            changed (`cannot_change_the_owners_role`).
        job_title: The member's job title.
    """

    name: str
    role: Literal["admin", "employee"]
    job_title: Literal["entrepreneur", "product_manager", "developer", "other"] | None


class SpaceProject(TypedDict, total=False):
    """A project as the space sees it.

    The full project object, including its settings, is returned by the [Projects
    API](https://signalwire.com/docs/apis/rest/projects/get-project).

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        type: The object type. Always `project`.
        id: The unique identifier of the project.
        name: The name of the project.
        created_at: The date and time when the project was created.
        updated_at: The date and time when the project was last updated.
    """

    type: Literal["project"]
    id: str
    name: str
    created_at: str
    updated_at: str


class MemberProject(TypedDict, total=False):
    """A root project a member is enabled for, with the subprojects reached through that enablement.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        type: The object type. Always `project`.
        id: The unique identifier of the project.
        name: The name of the project.
        created_at: The date and time when the project was created.
        updated_at: The date and time when the project was last updated.
        subprojects: The subprojects reached through this enablement. Present on the
            enablement endpoints only, not on the nested entries.
    """

    type: Literal["project"]
    id: str
    name: str
    created_at: str
    updated_at: str
    subprojects: list[SpaceProject]


class MemberProjectList(TypedDict, total=False):
    """A page of the root projects a member is enabled for.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        links: Pagination links for the list of projects.
        data: The root projects on this page, each with the subprojects reached through
            it.
    """

    links: SpacePaginationLinks
    data: list[MemberProject]


class Balance(TypedDict, total=False):
    """The current balance of the space and its auto top-up state.

    Amounts are given in microdollars (millionths of a US dollar) and again in dollars.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        type: The object type. Always `balance`.
        balance_in_microdollars: The current balance in microdollars.
        current_balance: The current balance in US dollars. The same value as
            `balance_in_microdollars`.
        low_balance_threshold_in_microdollars: The low balance threshold in
            microdollars.
        low_balance_threshold: The low balance threshold in US dollars. The same value
            as `low_balance_threshold_in_microdollars`.
        auto_topup_enabled: Whether auto top-up is enabled.
    """

    type: Literal["balance"]
    balance_in_microdollars: int
    current_balance: float
    low_balance_threshold_in_microdollars: int
    low_balance_threshold: float
    auto_topup_enabled: bool


class TopUpCreate(TypedDict, total=False):
    """Request body for charging a payment method and depositing the amount to the balance.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        amount_in_microdollars: The amount to charge and deposit, in microdollars. At
            least 5,000,000 (5.00 USD) and a whole number of cents, so a multiple of
            10,000.
        payment_method_id: The payment method to charge. Must name a payment method on
            this space (`payment_method_invalid`). List them with [List payment
            methods](https://signalwire.com/docs/apis/rest/space/billing/list-payment-methods).
    """

    amount_in_microdollars: int
    payment_method_id: str


class LowBalanceSetting(TypedDict, total=False):
    """How the space is notified when its balance falls below the threshold, and whether it tops itself up automatically.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        type: The object type. Always `low_balance_setting`.
        threshold_in_microdollars: The balance, in microdollars, below which
            notifications and auto top-up trigger. Falls back to the platform default
            when never configured.
        threshold: The threshold in US dollars. The same value as
            `threshold_in_microdollars`.
        send_email: Whether an email is sent when the balance falls below the threshold.
        send_webhook: Whether a webhook is sent when the balance falls below the
            threshold.
        webhook_url: The URL the low balance webhook is sent to, or `null` when none is
            set.
        webhook_method: The HTTP method used for the low balance webhook, or `null` when
            none is set.
        send_topup: Whether auto top-up is enabled.
        topup_amount_in_microdollars: The amount, in microdollars, deposited by each
            auto top-up. Can be `null`.
        topup_amount: The auto top-up amount in US dollars. The same value as
            `topup_amount_in_microdollars`.
        topup_payment_method_id: The payment method charged by auto top-up, or `null`
            when none is set.
    """

    type: Literal["low_balance_setting"]
    threshold_in_microdollars: int
    threshold: float
    send_email: bool
    send_webhook: bool
    webhook_url: str | None
    webhook_method: str | None
    send_topup: bool
    topup_amount_in_microdollars: int | None
    topup_amount: float | None
    topup_payment_method_id: str | None


class LowBalanceSettingUpdate(TypedDict, total=False):
    """Request body for updating low balance notifications and auto top-up.

    The update writes the whole setting, so omitted fields take their defaults.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        threshold_in_microdollars: The balance, in microdollars, below which
            notifications and auto top-up trigger. A whole number of cents, at least
            5,000,000 (5.00 USD) and at most 1,000,000,000,000 (1,000,000 USD). Defaults
            to the platform default when omitted.
        send_email: Whether to send an email when the balance falls below the threshold.
        send_webhook: Whether to send a webhook when the balance falls below the
            threshold.
        webhook_url: The URL to send the low balance webhook to. Required when
            `send_webhook` is `true` (`webhook_url_missing`).
        webhook_method: The HTTP method for the low balance webhook: `GET` or `POST`.
        send_topup: Whether to top the balance up automatically when it falls below the
            threshold. Some spaces are required to keep auto top-up on; disabling it
            there is rejected with `send_topup_cannot_be_disabled`.
        topup_amount_in_microdollars: The amount, in microdollars, to deposit on each
            auto top-up. Required when `send_topup` is `true` (`topup_amount_missing`).
            A whole number of cents and at least 10,000,000 (10.00 USD).
        topup_payment_method_id: The payment method to charge on each auto top-up.
            Required when `send_topup` is `true` (`topup_payment_method_missing`) and
            must name a payment method on this space (`topup_payment_method_invalid`).
    """

    threshold_in_microdollars: int
    send_email: bool
    send_webhook: bool
    webhook_url: str
    webhook_method: Literal["GET", "POST"]
    send_topup: bool
    topup_amount_in_microdollars: int
    topup_payment_method_id: str


class PaymentMethod(TypedDict, total=False):
    """A card on file for the space.

    Cards are added in the Dashboard; the API lists and deletes them.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        type: The object type. Always `payment_method`.
        id: The unique identifier of the payment method. Use it as `payment_method_id`
            when topping up or configuring auto top-up.
        brand: The card brand.
        last4: The last four digits of the card number.
        expires_month: The month the card expires, from 1 to 12.
        expires_year: The four-digit year the card expires.
        country: The ISO 3166-1 alpha-2 country code of the card.
        auto_topup_source: Whether this card is the one auto top-up charges. The active
            auto top-up source cannot be deleted.
    """

    type: Literal["payment_method"]
    id: str
    brand: str | None
    last4: str | None
    expires_month: int | None
    expires_year: int | None
    country: str | None
    auto_topup_source: bool


class SpacePaginationLinks(TypedDict, total=False):
    """Cursor pagination links.

    Filters given on the request are preserved in every link.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        self: The link to the current page.
        first: The link to the first page.
        next: The link to the next page. Only present when more results exist.
        prev: The link to the previous page. Only present when a previous page exists.
    """

    self: str
    first: str
    next: str
    prev: str


class SpaceStatusCode422(TypedDict, total=False):
    """The standard validation error body.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        errors: List of validation errors.
    """

    errors: list[Types_StatusCodes_RestApiErrorItem]


class Types_StatusCodes_RestApiErrorItem(TypedDict, total=False):
    """Details about a specific error.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        type: The category of error.
        code: A specific error code.
        message: A description of what caused the error.
        attribute: The request parameter that caused the error, if applicable.
        url: A link to documentation about this error.
    """

    type: str
    code: str
    message: str
    attribute: str | None
    url: str


class SpaceUnverifiedError(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime.

    Attributes:
        message: States that a phone number must be validated for the space before it
            can use the API.
    """

    message: str


class TopUpMessageError(TypedDict, total=False):
    """A top-up with the same `Idempotency-Key` is still in progress.

    Wait for it to finish, then replay the request with the same key to read its result.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        message: Why the request was rejected.
    """

    message: str


class TopUpDeclinedError(TypedDict, total=False):
    """The card was declined.

    This is not the standard validation error body: it carries the payment processor's
    stable decline code.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        message: A description of the decline.
        decline_code: The payment processor's stable decline code.
    """

    message: str | None
    decline_code: str


class TopUpDepositFailedError(TypedDict, total=False):
    """An upstream billing service was unavailable and the deposit to the space balance could not be completed.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        message: A description of the failure.
        code: A stable code for the failure.
    """

    message: str
    code: Literal["deposit_failed"]


GetSpaceResponse: TypeAlias = "Space"
UpdateSpaceRequest: TypeAlias = "SpaceUpdate"
UpdateSpaceResponse: TypeAlias = "Space"
GetGeographicPermissionsResponse: TypeAlias = "GeographicPermission"
UpdateGeographicPermissionsRequest: TypeAlias = "GeographicPermissionUpdate"
UpdateGeographicPermissionsResponse: TypeAlias = "GeographicPermission"
GetBillingProfileResponse: TypeAlias = "BillingProfile"
UpdateBillingProfileRequest: TypeAlias = "BillingProfileUpdate"
UpdateBillingProfileResponse: TypeAlias = "BillingProfile"
ListBillingStatementPeriodsResponse: TypeAlias = "BillingStatementPeriodList"
GetBillingStatementResponse: TypeAlias = "BillingStatement"
GetBillingStatementCsvResponse: TypeAlias = "str"
GetUsageResponse: TypeAlias = "Usage"
ListPaymentHistoryResponse: TypeAlias = "PaymentHistoryList"
ListMembersResponse: TypeAlias = "MemberList"
CreateMemberRequest: TypeAlias = "MemberCreate"
CreateMemberResponse: TypeAlias = "Member"
GetMemberResponse: TypeAlias = "Member"
UpdateMemberRequest: TypeAlias = "MemberUpdate"
UpdateMemberResponse: TypeAlias = "Member"
ListMemberProjectsResponse: TypeAlias = "MemberProjectList"
EnableMemberProjectResponse: TypeAlias = "MemberProject"
GetBalanceResponse: TypeAlias = "Balance"
CreateTopUpRequest: TypeAlias = "TopUpCreate"
CreateTopUpResponse: TypeAlias = "BalanceAdjustment"
GetLowBalanceSettingResponse: TypeAlias = "LowBalanceSetting"
UpdateLowBalanceSettingRequest: TypeAlias = "LowBalanceSettingUpdate"
UpdateLowBalanceSettingResponse: TypeAlias = "LowBalanceSetting"
ListPaymentMethodsResponse: TypeAlias = "list[PaymentMethod]"
