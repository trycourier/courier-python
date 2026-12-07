# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["Audience"]


class Audience(BaseModel):
    id: str
    """A unique identifier representing the audience_id"""

    created_at: str

    description: str
    """A description of the audience"""

    name: str
    """The name of the audience"""

    updated_at: str

    filter: Optional["AudienceFilterConfig"] = None
    """
    The audience's filter: a group of rules (`operator` and `filters`), or a single
    condition (`operator`, `path` and `value`).
    """

    operator: Optional[Literal["AND", "OR"]] = None
    """The logical operator (AND/OR) combining the top-level `filter.filters`.

    Convenience alias for `filter.operator`.
    """


from .shared.audience_filter_config import AudienceFilterConfig
