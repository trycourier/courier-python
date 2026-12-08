# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .locales import Locales
from .text_style import TextStyle
from .elemental_base_node import ElementalBaseNode
from .elemental_text_content import ElementalTextContent

__all__ = ["ElementalTextNode"]


class ElementalTextNode(ElementalBaseNode):
    """Represents a body of text to be rendered inside of the notification."""

    align: Optional[Literal["left", "center", "right", "full"]] = None
    """Text alignment."""

    background_color: Optional[str] = None
    """A background color for the text block. Any valid CSS color value."""

    border_color: Optional[str] = None
    """A border color for the text block. Any valid CSS color value."""

    border_size: Optional[str] = None
    """The border width for the text block, e.g. `1px`."""

    content: Optional[str] = None
    """The text content displayed in the notification.

    Either this field must be specified, or the elements field
    """

    elements: Optional[List[ElementalTextContent]] = None
    """The text as inline runs (string, link and img), each with its own styling.

    Set this, `content`, or both. When both are set, Courier uses `elements` and
    ignores `content`.
    """

    font_size: Optional[str] = None
    """CSS px font size for this text block, e.g.

    `16px`. Overrides the size of the `text_style` preset. Email only.
    """

    format: Optional[Literal["markdown"]] = None

    line_height: Optional[str] = None
    """CSS line height for this text block, as a px value or a unitless multiplier,
    e.g.

    `24px` or `1.5`. Email only.
    """

    locales: Optional[Locales] = None
    """Region specific content.

    See
    [locales docs](https://www.courier.com/docs/platform/content/elemental/locales/)
    for more details.
    """

    padding: Optional[str] = None
    """CSS padding for the text block, e.g. `8px 16px`."""

    text_style: Optional[TextStyle] = None
    """Allows the text to be rendered as a heading level."""
