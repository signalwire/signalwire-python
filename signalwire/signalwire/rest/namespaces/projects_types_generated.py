# AUTO-GENERATED from porting-sdk/rest-apis/projects/openapi.yaml — DO NOT EDIT.
# Regenerate: python3 porting-sdk/scripts/generate_python_rest_types.py
"""Typed ``projects`` REST API shapes, generated from the OpenAPI spec.

One ``TypedDict`` per spec schema plus per-operation ``*Request`` / ``*Response``
aliases. Every shape is static-only: at runtime each is a plain ``dict``, so a
differently-shaped server response is returned unchanged and never raises.
"""

from __future__ import annotations
from typing import Any, Literal, TypeAlias, TypedDict


class Project(TypedDict, total=False):
    """A project or subproject within the caller's project tree.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        id: The unique identifier of the project.
        name: The name of the project.
        parent_project_id: The unique identifier of the root project. `null` when this
            project is itself a root project.
        subproject: `true` when this project is a subproject.
        protect_recordings: When enabled, recordings created within the project require
            authentication to access.
        protect_message_media: When enabled, message media created within the project
            requires authentication to access.
        protect_fax_media: When enabled, fax media created within the project requires
            authentication to access.
        force_https_requests: When enabled, requests made to the project's webhooks and
            callbacks must use HTTPS.
        created_at: The date and time when the project was created.
        updated_at: The date and time when the project was last updated.
    """

    id: str
    name: str
    parent_project_id: str | None
    subproject: bool
    protect_recordings: bool
    protect_message_media: bool
    protect_fax_media: bool
    force_https_requests: bool
    created_at: str
    updated_at: str


class ProjectCreate(TypedDict, total=False):
    """Request body for creating a subproject.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        name: Project name. **Required.** Max 250 characters.
        protect_recordings: When enabled, recordings created within the project require
            authentication to access.
        protect_message_media: When enabled, message media created within the project
            requires authentication to access.
        protect_fax_media: When enabled, fax media created within the project requires
            authentication to access.
        force_https_requests: When enabled, requests made to the project's webhooks and
            callbacks must use HTTPS.
        parent_project_id: The parent project for the new subproject. Used under
            Personal Access Token auth; ignored when authenticating with a project API
            token.
    """

    name: str
    protect_recordings: bool
    protect_message_media: bool
    protect_fax_media: bool
    force_https_requests: bool
    parent_project_id: str


class ProjectUpdate(TypedDict, total=False):
    """Request body for updating a project's name and settings.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        name: Project name. Max 250 characters. Defaults to the current name when
            omitted.
    """

    name: str
    protect_recordings: bool
    protect_message_media: bool
    protect_fax_media: bool
    force_https_requests: bool


class ProjectList(TypedDict, total=False):
    """A page of projects.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        links: Pagination links for the list of projects.
        data: The projects on this page.
    """

    links: dict[str, Any]
    data: list[Project]


class ProjectStatusCode422(TypedDict, total=False):
    """The request contains invalid parameters or violates a business rule.

    See errors for details.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        errors: List of validation or business-rule errors.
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
        attribute: The request parameter that caused the error, or null for
            project-level errors.
        url: A link to documentation about this error.
    """

    type: str
    code: str
    message: str
    attribute: str | None
    url: str


class Types_StatusCodes_StatusCode401(TypedDict, total=False):
    """Access is unauthorized.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    error: Literal["Unauthorized"]


class Types_StatusCodes_StatusCode403(TypedDict, total=False):
    """The API token lacks the required `Management` scope.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    error: Literal["Forbidden"]


class Types_StatusCodes_StatusCode404(TypedDict, total=False):
    """The server cannot find the requested resource.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    error: Literal["Not Found"]


ListProjectsResponse: TypeAlias = "ProjectList"
CreateSubprojectRequest: TypeAlias = "ProjectCreate"
CreateSubprojectResponse: TypeAlias = "ProjectWithSigningKey"
GetProjectResponse: TypeAlias = "Project"
UpdateProjectRequest: TypeAlias = "ProjectUpdate"
UpdateProjectResponse: TypeAlias = "Project"
RotateSigningKeyResponse: TypeAlias = "ProjectWithSigningKey"


# Aliases of one concrete ``dict`` type, emitted unquoted and last so the name stays
# callable at runtime (``ConnectDeviceSingle(to=...)`` builds a dict, as it did when the
# name was a TypedDict).
ProjectWithSigningKey: TypeAlias = dict[str, Any]
