# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .locales import Locales
from .elemental_base_node import ElementalBaseNode
from .elemental_list_item_node import ElementalListItemNode

__all__ = ["ElementalListNode"]


class ElementalListNode(ElementalBaseNode):
    """Renders an ordered (numbered) or unordered (bulleted) list.

    Each child is a `list-item`. Lists nest up to 5 levels deep.
    """

    elements: List[ElementalListItemNode]
    """The list's items."""

    list_type: Literal["ordered", "unordered"]
    """Whether the list is numbered (`ordered`) or bulleted (`unordered`)."""

    font_size: Optional[str] = None
    """CSS px font size for the whole list, e.g. `16px`. Email only."""

    img_href: Optional[str] = FieldInfo(alias="imgHref", default=None)
    """A link URL for the bullet image."""

    img_src: Optional[str] = FieldInfo(alias="imgSrc", default=None)
    """The URL of an image to use as the bullet."""

    line_height: Optional[str] = None
    """CSS line height for the whole list, as a px value or a unitless multiplier, e.g.

    `24px` or `1.5`. Email only.
    """

    locales: Optional[Locales] = None
    """Region specific content.

    See
    [locales docs](https://www.courier.com/docs/platform/content/elemental/locales/)
    for more details.
    """

    padding: Optional[str] = None
    """CSS padding for the list."""
