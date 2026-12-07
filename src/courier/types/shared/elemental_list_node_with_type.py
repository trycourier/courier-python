# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from .elemental_list_node import ElementalListNode

__all__ = ["ElementalListNodeWithType"]


class ElementalListNodeWithType(ElementalListNode):
    """Renders an ordered (numbered) or unordered (bulleted) list.

    Each child is a `list-item`. Lists nest up to 5 levels deep.
    """

    type: Optional[Literal["list"]] = None
