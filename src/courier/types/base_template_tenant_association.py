# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["BaseTemplateTenantAssociation"]


class BaseTemplateTenantAssociation(BaseModel):
    id: str
    """The template's id"""

    created_at: str
    """The timestamp at which the template was created"""

    published_at: Optional[str] = None
    """The timestamp at which the template was published.

    Null when the template has never been published.
    """

    updated_at: str
    """The timestamp at which the template was last updated"""

    version: str
    """The template's version.

    Listing or reading the tenant's templates returns "v0", the published version. A
    template that has never been published returns its draft version instead.
    Creating, replacing or publishing returns the version as "v" followed by an ISO
    8601 timestamp (e.g., "v2026-11-20T15:04:05.123Z").
    """
