# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, TypedDict

__all__ = ["AudienceUpdateParams"]


class AudienceUpdateParams(TypedDict, total=False):
    description: Optional[str]
    """A description of the audience"""

    filter: Optional["AudienceFilterConfig"]
    """
    The audience's filter: a group of rules (`operator` and `filters`), or a single
    condition (`operator`, `path` and `value`).
    """

    name: Optional[str]
    """The name of the audience"""

    operator: Optional[Literal["AND", "OR"]]
    """The logical operator (AND/OR) combining the top-level `filter.filters`.

    Convenience alias for `filter.operator`: if set, it is applied to the top-level
    filter group. Prefer setting `operator` directly inside `filter`.
    """


from .shared_params.audience_filter_config import AudienceFilterConfig
