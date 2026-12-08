# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo
from .shared_params.utm import Utm
from .shared_params.list_recipient import ListRecipient
from .shared_params.user_recipient import UserRecipient
from .shared_params.message_context import MessageContext
from .shared_params.slack_recipient import SlackRecipient
from .shared_params.message_channels import MessageChannels
from .shared_params.elemental_content import ElementalContent
from .shared_params.message_providers import MessageProviders
from .shared_params.webhook_recipient import WebhookRecipient
from .shared_params.audience_recipient import AudienceRecipient
from .shared_params.ms_teams_recipient import MsTeamsRecipient
from .shared_params.pagerduty_recipient import PagerdutyRecipient
from .shared_params.list_pattern_recipient import ListPatternRecipient
from .shared_params.elemental_content_sugar import ElementalContentSugar

__all__ = [
    "SendMessageParams",
    "Message",
    "MessageContent",
    "MessageDelay",
    "MessageExpiry",
    "MessageMetadata",
    "MessagePreferences",
    "MessageRouting",
    "MessageTimeout",
    "MessageTo",
    "MessageToUnionMember8",
]


class SendMessageParams(TypedDict, total=False):
    message: Required[Message]
    """The message property has the following primary top-level properties.

    They define the destination and content of the message.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_idempotency_expiration: Annotated[str, PropertyInfo(alias="x-idempotency-expiration")]


MessageContent: TypeAlias = Union[ElementalContentSugar, ElementalContent]


class MessageDelay(TypedDict, total=False):
    duration: Optional[int]
    """The duration of the delay in milliseconds."""

    timezone: Optional[str]
    """IANA timezone identifier (e.g., "America/Los_Angeles", "UTC").

    Used when resolving opening hours expressions. Takes precedence over user
    profile timezone settings.
    """

    until: Optional[str]
    """ISO 8601 timestamp or opening_hours-like format."""


class MessageExpiry(TypedDict, total=False):
    expires_in: Required[Union[str, int]]
    """Duration in ms or ISO8601 duration (e.g. P1DT4H)."""

    expires_at: Optional[str]
    """Epoch or ISO8601 timestamp with timezone."""


class MessageMetadata(TypedDict, total=False):
    event: Optional[str]

    tags: Optional[SequenceNotStr[str]]

    trace_id: Optional[str]

    utm: Optional[Utm]


class MessagePreferences(TypedDict, total=False):
    subscription_topic_id: Required[str]
    """The subscription topic to apply to the message."""


class MessageRouting(TypedDict, total=False):
    """Customize which channels/providers Courier may deliver the message through."""

    channels: Required[SequenceNotStr["MessageRoutingChannel"]]
    """A list of channels or providers (or nested routing rules)."""

    method: Required[Literal["all", "single"]]


class MessageTimeout(TypedDict, total=False):
    channel: Optional[Dict[str, int]]

    criteria: Optional[Literal["no-escalation", "delivered", "viewed", "engaged"]]

    escalation: Optional[int]

    message: Optional[int]

    provider: Optional[Dict[str, int]]


MessageToUnionMember8: TypeAlias = Union[
    UserRecipient,
    AudienceRecipient,
    ListRecipient,
    ListPatternRecipient,
    SlackRecipient,
    MsTeamsRecipient,
    PagerdutyRecipient,
    WebhookRecipient,
]

MessageTo: TypeAlias = Union[
    UserRecipient,
    AudienceRecipient,
    ListRecipient,
    ListPatternRecipient,
    SlackRecipient,
    MsTeamsRecipient,
    PagerdutyRecipient,
    WebhookRecipient,
    Iterable[MessageToUnionMember8],
]


class Message(TypedDict, total=False):
    """The message property has the following primary top-level properties.

    They define the destination and content of the message.
    """

    brand_id: Optional[str]

    channels: Optional[MessageChannels]
    """Define run-time configuration for channels.

    Valid ChannelId's: email, sms, push, inbox, direct_message, banner, webhook.
    """

    content: MessageContent
    """
    Describes content that will work for email, inbox, push, chat, or any channel
    id.
    """

    context: Optional[MessageContext]

    data: Optional[Dict[str, object]]

    delay: Optional[MessageDelay]

    expiry: Optional[MessageExpiry]

    metadata: Optional[MessageMetadata]

    preferences: Optional[MessagePreferences]

    providers: Optional[MessageProviders]

    routing: Optional[MessageRouting]
    """Customize which channels/providers Courier may deliver the message through."""

    template: Optional[str]
    """The template to send: a workspace template's id or alias.

    To send a tenant's own version of a template, use `tenant/<template_id>` (the
    word `tenant` is literal) and set the tenant in `context.tenant_id`.
    """

    timeout: Optional[MessageTimeout]

    to: Optional[MessageTo]
    """The recipient or a list of recipients of the message"""


from .shared_params.message_routing_channel import MessageRoutingChannel
