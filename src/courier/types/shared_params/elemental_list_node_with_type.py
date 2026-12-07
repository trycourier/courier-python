# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required

from .elemental_list_node import ElementalListNode

__all__ = ["ElementalListNodeWithType"]


class ElementalListNodeWithType(ElementalListNode, total=False):
    """Renders an ordered (numbered) or unordered (bulleted) list.

    Each child is a `list-item`. Lists nest up to 5 levels deep.
    """

    type: Required[Literal["list"]]
