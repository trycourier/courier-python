# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Iterable, Optional
from typing_extensions import Literal, Required, TypedDict

from .locales import Locales

__all__ = ["ElementalListItemNode"]

_ElementalListItemNodeReservedKeywords = TypedDict(
    "_ElementalListItemNodeReservedKeywords",
    {
        "if": Optional[str],
    },
    total=False,
)


class ElementalListItemNode(_ElementalListItemNodeReservedKeywords, total=False):
    """One item of a list."""

    elements: Required[Iterable[Dict[str, object]]]
    """
    The item's content: inline runs (`string`, `link` or `img`, as in a text
    element's `elements`), and optionally a nested `list`.
    """

    type: Required[Literal["list-item"]]

    id: Optional[str]

    background_color: Optional[str]

    border_color: Optional[str]

    border_size: Optional[str]

    locales: Optional[Locales]
    """Region specific content.

    See
    [locales docs](https://www.courier.com/docs/platform/content/elemental/locales/)
    for more details.
    """

    loop: Optional[str]
    """A data path to repeat the item for each entry of."""

    padding: Optional[str]
