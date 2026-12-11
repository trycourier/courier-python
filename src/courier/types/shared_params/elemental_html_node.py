# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required

from .locales import Locales
from .elemental_base_node import ElementalBaseNode

__all__ = ["ElementalHTMLNode"]


class ElementalHTMLNode(ElementalBaseNode, total=False):
    """Raw HTML string inside an Elemental document.

    When rendering a message, this node is turned into output only for the email channel; for other channels it produces no blocks.
    """

    content: Required[str]
    """Raw HTML string to render inside the notification.

    Supports Handlebars. How a variable resolves depends on the content's `scope`.
    Under `strict`, which every notification template uses, write `{{data.name}}`,
    `{{profile.email}}`, `{{tenant.name}}`, or `{{$.item.name}}` inside a `loop`,
    because a bare `{{name}}` renders as an empty string. Under `default`, which
    inline `message.content` and tenant templates use when `scope` is left out,
    `{{name}}` reads the send's `data` and `{{data.name}}` renders as an empty
    string. Block helpers such as `{{#if ...}}` and partials work under both.
    """

    locales: Optional[Locales]
    """Region specific content.

    See
    [locales docs](https://www.courier.com/docs/platform/content/elemental/locales/)
    for more details.
    """
