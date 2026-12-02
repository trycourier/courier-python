# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

from .user_token_param import UserTokenParam

__all__ = ["TokenAddMultipleParams"]


class TokenAddMultipleParams(TypedDict, total=False):
    tokens: Required[Iterable[UserTokenParam]]
    """Every device token the user should have after this call."""
