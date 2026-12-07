# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal, Required, Annotated

from .locales import Locales
from ..._utils import PropertyInfo
from .elemental_base_node import ElementalBaseNode
from .elemental_list_item_node import ElementalListItemNode

__all__ = ["ElementalListNode"]


class ElementalListNode(ElementalBaseNode, total=False):
    """Renders an ordered (numbered) or unordered (bulleted) list.

    Each child is a `list-item`. Lists nest up to 5 levels deep.
    """

    elements: Required[Iterable[ElementalListItemNode]]
    """The list's items."""

    list_type: Required[Literal["ordered", "unordered"]]
    """Whether the list is numbered (`ordered`) or bulleted (`unordered`)."""

    font_size: Optional[str]
    """CSS px font size for the whole list, e.g. `16px`. Email only."""

    img_href: Annotated[Optional[str], PropertyInfo(alias="imgHref")]
    """A link URL for the bullet image."""

    img_src: Annotated[Optional[str], PropertyInfo(alias="imgSrc")]
    """The URL of an image to use as the bullet."""

    line_height: Optional[str]
    """CSS line height for the whole list, as a px value or a unitless multiplier, e.g.

    `24px` or `1.5`. Email only.
    """

    locales: Optional[Locales]
    """Region specific content.

    See
    [locales docs](https://www.courier.com/docs/platform/content/elemental/locales/)
    for more details.
    """

    padding: Optional[str]
    """CSS padding for the list."""
