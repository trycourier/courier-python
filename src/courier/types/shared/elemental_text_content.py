# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["ElementalTextContent"]


class ElementalTextContent(BaseModel):
    """
    One inline run of a text element: a `string` with `content`, a `link` with `content` and `href`, or an `img` with `src`. Style fields apply to the run.
    """

    type: Literal["string", "link", "img"]

    alt_text: Optional[str] = None
    """Alternate text for an `img`."""

    background_color: Optional[str] = None
    """CSS background color behind the run's text, such as `#FFF59D`.

    Use a hex, `rgb()`, `hsl()`, or named color. Applies to email.
    """

    bold: Optional[bool] = None

    color: Optional[str] = None
    """CSS color of the run's text."""

    content: Optional[str] = None
    """The run's text.

    Required for `string` and `link`. Supports Handlebars. How a variable resolves
    depends on the content's `scope`. Under `strict`, which every notification
    template uses, write `{{data.name}}`, `{{profile.email}}`, `{{tenant.name}}`, or
    `{{$.item.name}}` inside a `loop`, because a bare `{{name}}` renders as an empty
    string. Under `default`, which inline `message.content` and tenant templates use
    when `scope` is left out, `{{name}}` reads the send's `data` and `{{data.name}}`
    renders as an empty string. Block helpers such as `{{#if ...}}` and partials
    work under both.
    """

    disable_tracking: Optional[bool] = None
    """Turns off click tracking for a `link` or `img`."""

    font_size: Optional[str] = None
    """CSS font size of the run's text, such as `16px`."""

    highlight: Optional[str] = None
    """CSS background color behind the run's text."""

    href: Optional[str] = None
    """The URL a `link` (required) or an `img` opens.

    Supports Handlebars, resolved the same way as `content`.
    """

    italic: Optional[bool] = None

    src: Optional[str] = None
    """The image URL. Required for `img`."""

    strikethrough: Optional[bool] = None

    underline: Optional[bool] = None

    width: Optional[str] = None
    """CSS width for an `img`, such as `50px`."""
