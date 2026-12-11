# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from typing_extensions import TypeAlias

from ..._models import BaseModel

__all__ = ["Locales", "LocalesItem"]


class LocalesItem(BaseModel):
    """One element's content for one locale.

    Set the fields of the element being localized: `content` for text, quote and html, `title` for meta, `href` and `src` for action and image, and `elements` or `raw` for channel, list and list-item. Handlebars in these overrides resolves the same way as in the underlying field, following the content's `scope`.
    """

    content: Optional[str] = None

    elements: Optional[List[Dict[str, object]]] = None
    """The elements to render for this locale instead of the element's own."""

    href: Optional[str] = None

    raw: Optional[Dict[str, object]] = None
    """Raw provider content for this locale instead of the channel's own."""

    src: Optional[str] = None

    title: Optional[str] = None


Locales: TypeAlias = Dict[str, LocalesItem]
