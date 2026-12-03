# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Optional

from .._models import BaseModel
from .shared.recipient_preferences import RecipientPreferences

__all__ = ["ProfileRetrieveResponse"]


class ProfileRetrieveResponse(BaseModel):
    profile: Dict[str, object]

    preferences: Optional[RecipientPreferences] = None
    """
    The legacy per-notification and per-category preferences: an object with
    `notifications` (keyed by notification template ID) and `categories` (keyed by
    category ID), or `{}` when none are set. Sends still apply them, and replacing
    the profile leaves them unchanged. Subscription topic preferences are at
    `GET /users/{user_id}/preferences`.
    """
