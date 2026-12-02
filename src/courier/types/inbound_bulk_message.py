# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Optional
from typing_extensions import TypeAlias

from .._models import BaseModel
from .shared.utm import Utm
from .shared.message_channels import MessageChannels
from .shared.elemental_content import ElementalContent
from .shared.message_providers import MessageProviders
from .shared.elemental_content_sugar import ElementalContentSugar

__all__ = ["InboundBulkMessage", "Content", "Message", "MessageContent", "MessageMetadata"]

Content: TypeAlias = Union[ElementalContentSugar, ElementalContent, None]

MessageContent: TypeAlias = Union[ElementalContentSugar, ElementalContent]


class MessageMetadata(BaseModel):
    event: Optional[str] = None

    tags: Optional[List[str]] = None

    trace_id: Optional[str] = None

    utm: Optional[Utm] = None


class Message(BaseModel):
    """A send-style message to send to each user's `to`.

    When set, the job sends this and ignores `event`.
    """

    brand_id: Optional[str] = None

    channels: Optional[MessageChannels] = None

    content: Optional[MessageContent] = None
    """Elemental content to send instead of a template."""

    data: Optional[Dict[str, object]] = None
    """Data for every user, merged with each user's own `data`."""

    metadata: Optional[MessageMetadata] = None

    providers: Optional[MessageProviders] = None

    routing: Optional["MessageRouting"] = None

    template: Optional[str] = None
    """Template ID or alias to send."""


class InboundBulkMessage(BaseModel):
    """The message every user in the job gets.

    By default the job sends the template that `event` maps to, to each user's `recipient`. Set `message` instead to send a send-style message (a `template` or `content`) to each user's `to`. `event` is still required then, but ignored.
    """

    event: str
    """An event ID mapped to a template (for example `welcome-email`), or a template
    ID.

    Ignored when `message` is set.
    """

    brand: Optional[str] = None

    content: Optional[Content] = None
    """Ignored.

    To send Elemental content, put it in `message.content` instead of setting
    `event`.
    """

    data: Optional[Dict[str, object]] = None

    locale: Optional[Dict[str, Dict[str, object]]] = None

    message: Optional[Message] = None
    """A send-style message to send to each user's `to`.

    When set, the job sends this and ignores `event`.
    """

    override: Optional[Dict[str, object]] = None

    template: Optional[str] = None
    """Ignored.

    To send a template, put it in `message.template` instead of setting `event`.
    """


from .shared.message_routing import MessageRouting
