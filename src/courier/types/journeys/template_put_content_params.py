# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo
from ..notification_template_state import NotificationTemplateState
from ..shared_params.elemental_node import ElementalNode

__all__ = ["TemplatePutContentParams", "Content"]


class TemplatePutContentParams(TypedDict, total=False):
    template_id: Required[Annotated[str, PropertyInfo(alias="templateId")]]

    content: Required[Content]
    """Elemental content payload. It replaces the template's draft content."""

    state: NotificationTemplateState
    """Template state. Defaults to `DRAFT`."""


class Content(TypedDict, total=False):
    """Elemental content payload. It replaces the template's draft content."""

    elements: Required[Iterable[ElementalNode]]

    version: Required[str]
    """The Elemental content version.

    Use `2022-01-01`. A request without it is rejected.
    """
