# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Iterable, Optional
from typing_extensions import TypeAlias, TypedDict

__all__ = ["Locales", "LocalesItem"]


class LocalesItem(TypedDict, total=False):
    """One element's content for one locale.

    Set the fields of the element being localized: `content` for text, quote and html, `title` for meta, `href` and `src` for action and image, and `elements` or `raw` for channel, list and list-item. Handlebars in these overrides resolves the same way as in the underlying field, following the content's `scope`.
    """

    content: Optional[str]

    elements: Optional[Iterable[Dict[str, object]]]
    """The elements to render for this locale instead of the element's own."""

    href: Optional[str]

    raw: Optional[Dict[str, object]]
    """Raw provider content for this locale instead of the channel's own."""

    src: Optional[str]

    title: Optional[str]


Locales: TypeAlias = Dict[str, LocalesItem]
