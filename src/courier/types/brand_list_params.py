# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["BrandListParams"]


class BrandListParams(TypedDict, total=False):
    cursor: Optional[str]
    """A unique identifier that allows for fetching the next set of brands."""

    limit: int
    """The number of brands to return per page.

    Defaults to 100, which is also the maximum.
    """
