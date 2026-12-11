# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["ElementalTextContent"]


class ElementalTextContent(TypedDict, total=False):
    """
    One inline run of a text element: a `string` with `content`, a `link` with `content` and `href`, or an `img` with `src`. Style fields apply to the run.
    """

    type: Required[Literal["string", "link", "img"]]

    alt_text: str
    """Alternate text for an `img`."""

    background_color: str
    """CSS background color behind the run's text, such as `#FFF59D`.

    Use a hex, `rgb()`, `hsl()`, or named color. Applies to email.
    """

    bold: bool

    color: str
    """CSS color of the run's text."""

    content: str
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

    disable_tracking: bool
    """Turns off click tracking for a `link` or `img`."""

    font_size: str
    """CSS font size of the run's text, such as `16px`."""

    highlight: str
    """CSS background color behind the run's text."""

    href: str
    """The URL a `link` (required) or an `img` opens.

    Supports Handlebars, resolved the same way as `content`.
    """

    italic: bool

    src: str
    """The image URL. Required for `img`."""

    strikethrough: bool

    underline: bool

    width: str
    """CSS width for an `img`, such as `50px`."""
