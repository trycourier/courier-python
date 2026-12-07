# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import TypedDict

from .filter_value import FilterValue

__all__ = ["AudienceFilterConfig"]


class AudienceFilterConfig(TypedDict, total=False):
    """
    The audience's filter: a group of rules (`operator` and `filters`), or a single condition (`operator`, `path` and `value`).
    """

    filters: Iterable["FilterConfig"]
    """Array of filter rules (single conditions or nested groups). Used for a group."""

    operator: str
    """For a group, the logical operator (AND/OR) combining the rules in `filters`.

    Required when `filters` contains more than one rule. If omitted, the top-level
    `operator` field on the request is used instead. For a single condition, a
    comparison operator such as `EQ` or `GT`.
    """

    path: str
    """The attribute path from the user profile to filter on.

    Used for a single condition.
    """

    value: FilterValue
    """The value to compare against: a string, number or boolean.

    Send numbers and booleans as JSON numbers and booleans, because `EQ` compares
    types too, so `"true"` doesn't match `true`. Required for single filter
    conditions, not used for nested filter groups.
    """


from .filter_config import FilterConfig
