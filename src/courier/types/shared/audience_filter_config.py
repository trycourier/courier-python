# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional

from ..._models import BaseModel
from .filter_value import FilterValue

__all__ = ["AudienceFilterConfig"]


class AudienceFilterConfig(BaseModel):
    """
    The audience's filter: a group of rules (`operator` and `filters`), or a single condition (`operator`, `path` and `value`).
    """

    filters: Optional[List["FilterConfig"]] = None
    """Array of filter rules (single conditions or nested groups). Used for a group."""

    operator: Optional[str] = None
    """For a group, the logical operator (AND/OR) combining the rules in `filters`.

    Required when `filters` contains more than one rule. If omitted, the top-level
    `operator` field on the request is used instead. For a single condition, a
    comparison operator such as `EQ` or `GT`.
    """

    path: Optional[str] = None
    """The attribute path from the user profile to filter on.

    Used for a single condition.
    """

    value: Optional[FilterValue] = None
    """The value to compare against: a string, number or boolean.

    Send numbers and booleans as JSON numbers and booleans, because `EQ` compares
    types too, so `"true"` doesn't match `true`. Required for single filter
    conditions, not used for nested filter groups.
    """


from .filter_config import FilterConfig
