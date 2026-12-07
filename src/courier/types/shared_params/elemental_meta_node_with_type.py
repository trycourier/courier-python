# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required

from .elemental_meta_node import ElementalMetaNode

__all__ = ["ElementalMetaNodeWithType"]


class ElementalMetaNodeWithType(ElementalMetaNode, total=False):
    """
    The meta element contains information describing the notification that may  be used by a particular channel or provider. One important field is the title  field which will be used as the title for channels that support it. Unlike other elements, meta does not support `if`. For a conditional subject, use Handlebars in `title`, for example `{{#if data.isUrgent}}Urgent{{else}}Update{{/if}}`.
    """

    type: Required[Literal["meta"]]
