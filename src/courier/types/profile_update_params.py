# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

__all__ = ["ProfileUpdateParams", "Patch"]


class ProfileUpdateParams(TypedDict, total=False):
    patch: Required[Iterable[Patch]]
    """List of patch operations to apply to the profile."""


_PatchReservedKeywords = TypedDict(
    "_PatchReservedKeywords",
    {
        "from": str,
    },
    total=False,
)


class Patch(_PatchReservedKeywords, total=False):
    """One JSON Patch (RFC 6902) operation."""

    op: Required[str]
    """The operation to perform: `add`, `remove`, `replace`, `move`, `copy` or `test`."""

    path: Required[str]
    """The JSON Pointer to the part of the profile to operate on, such as `/email`."""

    value: object
    """
    The value for `add`, `replace` and `test`, as any JSON value: a string, number,
    boolean, object, array or null. `remove`, `move` and `copy` take no value.
    """
