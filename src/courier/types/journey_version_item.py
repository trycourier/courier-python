# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["JourneyVersionItem"]


class JourneyVersionItem(BaseModel):
    """A published version of a journey."""

    created: Optional[int] = None
    """When the journey was created, in epoch milliseconds.

    It's the same on every version, so use `published` for when this version went
    live.
    """

    creator: Optional[str] = None

    name: str

    published: Optional[int] = None
    """When this version was published, in epoch milliseconds."""

    version: str
    """The version id, such as `v2`. Pass it to publish to roll back to this version."""
