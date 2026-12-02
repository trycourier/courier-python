# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Required, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .shared_params.utm import Utm
from .shared_params.message_channels import MessageChannels
from .shared_params.elemental_content import ElementalContent
from .shared_params.message_providers import MessageProviders
from .shared_params.elemental_content_sugar import ElementalContentSugar

__all__ = ["InboundBulkMessageParam", "Content", "Message", "MessageContent", "MessageMetadata"]

Content: TypeAlias = Union[ElementalContentSugar, ElementalContent]

MessageContent: TypeAlias = Union[ElementalContentSugar, ElementalContent]


class MessageMetadata(TypedDict, total=False):
    event: Optional[str]

    tags: Optional[SequenceNotStr[str]]

    trace_id: Optional[str]

    utm: Optional[Utm]


class Message(TypedDict, total=False):
    """A send-style message to send to each user's `to`.

    When set, the job sends this and ignores `event`.
    """

    brand_id: str

    channels: MessageChannels

    content: MessageContent
    """Elemental content to send instead of a template."""

    data: Dict[str, object]
    """Data for every user, merged with each user's own `data`."""

    metadata: MessageMetadata

    providers: MessageProviders

    routing: "MessageRouting"

    template: str
    """Template ID or alias to send."""


class InboundBulkMessageParam(TypedDict, total=False):
    """The message every user in the job gets.

    By default the job sends the template that `event` maps to, to each user's `recipient`. Set `message` instead to send a send-style message (a `template` or `content`) to each user's `to`. `event` is still required then, but ignored.
    """

    event: Required[str]
    """An event ID mapped to a template (for example `welcome-email`), or a template
    ID.

    Ignored when `message` is set.
    """

    brand: Optional[str]

    content: Optional[Content]
    """Ignored.

    To send Elemental content, put it in `message.content` instead of setting
    `event`.
    """

    data: Optional[Dict[str, object]]

    locale: Optional[Dict[str, Dict[str, object]]]

    message: Message
    """A send-style message to send to each user's `to`.

    When set, the job sends this and ignores `event`.
    """

    override: Optional[Dict[str, object]]

    template: Optional[str]
    """Ignored.

    To send a template, put it in `message.template` instead of setting `event`.
    """


from .shared_params.message_routing import MessageRouting
