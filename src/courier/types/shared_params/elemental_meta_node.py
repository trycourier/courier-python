# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

from ..._types import SequenceNotStr

__all__ = ["ElementalMetaNode"]


class ElementalMetaNode(TypedDict, total=False):
    """
    The meta element contains information describing the notification that may  be used by a particular channel or provider. One important field is the title  field which will be used as the title for channels that support it. Unlike other elements, meta does not support `if`. For a conditional subject, use Handlebars in `title`, for example `{{#if data.isUrgent}}Urgent{{else}}Update{{/if}}`.
    """

    channels: Optional[SequenceNotStr[str]]

    loop: Optional[str]

    ref: Optional[str]

    title: Optional[str]
    """The title to be displayed by supported channels.

    For example, the email subject. Supports Handlebars, which is how to make it
    conditional.
    """
