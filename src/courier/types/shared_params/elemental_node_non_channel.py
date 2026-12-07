# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Required, TypeAlias

from .elemental_html_node import ElementalHTMLNode
from .elemental_list_node import ElementalListNode
from .elemental_meta_node import ElementalMetaNode
from .elemental_text_node import ElementalTextNode
from .elemental_image_node import ElementalImageNode
from .elemental_quote_node import ElementalQuoteNode
from .elemental_action_node import ElementalActionNode
from .elemental_divider_node import ElementalDividerNode

__all__ = [
    "ElementalNodeNonChannel",
    "UnionMember0",
    "UnionMember1",
    "UnionMember2",
    "UnionMember3",
    "UnionMember4",
    "UnionMember5",
    "UnionMember6",
    "UnionMember7",
]


class UnionMember0(ElementalTextNode, total=False):
    """Represents a body of text to be rendered inside of the notification."""

    type: Required[Literal["text"]]


class UnionMember1(ElementalMetaNode, total=False):
    """
    The meta element contains information describing the notification that may  be used by a particular channel or provider. One important field is the title  field which will be used as the title for channels that support it. Unlike other elements, meta does not support `if`. For a conditional subject, use Handlebars in `title`, for example `{{#if data.isUrgent}}Urgent{{else}}Update{{/if}}`.
    """

    type: Required[Literal["meta"]]


class UnionMember2(ElementalImageNode, total=False):
    """Used to embed an image into the notification."""

    type: Required[Literal["image"]]


class UnionMember3(ElementalActionNode, total=False):
    """Allows the user to execute an action. Can be a button or a link."""

    type: Required[Literal["action"]]


class UnionMember4(ElementalDividerNode, total=False):
    """Renders a dividing line between elements."""

    type: Required[Literal["divider"]]


class UnionMember5(ElementalQuoteNode, total=False):
    """Renders a quote block."""

    type: Required[Literal["quote"]]


class UnionMember6(ElementalListNode, total=False):
    """Renders an ordered (numbered) or unordered (bulleted) list.

    Each child is a `list-item`. Lists nest up to 5 levels deep.
    """

    type: Required[Literal["list"]]


class UnionMember7(ElementalHTMLNode, total=False):
    """Raw HTML string inside an Elemental document.

    When rendering a message, this node is turned into output only for the email channel; for other channels it produces no blocks.
    """

    type: Required[Literal["html"]]


ElementalNodeNonChannel: TypeAlias = Union[
    UnionMember0, UnionMember1, UnionMember2, UnionMember3, UnionMember4, UnionMember5, UnionMember6, UnionMember7
]
