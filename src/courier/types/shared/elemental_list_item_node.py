# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .locales import Locales
from ..._models import BaseModel

__all__ = ["ElementalListItemNode"]


class ElementalListItemNode(BaseModel):
    """One item of a list."""

    elements: List[Dict[str, object]]
    """
    The item's content: inline runs (`string`, `link` or `img`, as in a text
    element's `elements`), and optionally a nested `list`.
    """

    type: Literal["list-item"]

    id: Optional[str] = None

    background_color: Optional[str] = None

    border_color: Optional[str] = None

    border_size: Optional[str] = None

    if_: Optional[str] = FieldInfo(alias="if", default=None)
    """A condition that decides whether the item renders."""

    locales: Optional[Locales] = None
    """Region specific content.

    See
    [locales docs](https://www.courier.com/docs/platform/content/elemental/locales/)
    for more details.
    """

    loop: Optional[str] = None
    """A data path to repeat the item for each entry of."""

    padding: Optional[str] = None
