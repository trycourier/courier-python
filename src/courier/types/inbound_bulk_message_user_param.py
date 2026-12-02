# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional
from typing_extensions import TypedDict

from .shared_params.user_recipient import UserRecipient
from .shared_params.recipient_preferences import RecipientPreferences

__all__ = ["InboundBulkMessageUserParam"]


class InboundBulkMessageUserParam(TypedDict, total=False):
    data: object
    """User-specific data that will be merged with message.data"""

    preferences: Optional[RecipientPreferences]

    profile: Optional[Dict[str, object]]
    """User profile information.

    For email-based bulk jobs, `profile.email` is required for provider routing to
    determine if the message can be delivered. The email address should be provided
    here rather than in `to.email`.
    """

    recipient: Optional[str]
    """The user's ID.

    With `message.event`, this is who the message goes to. With `message.message`,
    the message goes to `to`.
    """

    to: Optional[UserRecipient]
    """Who the message goes to with `message.message`.

    For email routing, put the address in `profile.email`, not `to.email`.
    """
