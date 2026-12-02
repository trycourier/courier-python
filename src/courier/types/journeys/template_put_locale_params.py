# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Iterable
from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo
from ..notification_template_state import NotificationTemplateState

__all__ = ["TemplatePutLocaleParams", "Element"]


class TemplatePutLocaleParams(TypedDict, total=False):
    template_id: Required[Annotated[str, PropertyInfo(alias="templateId")]]

    notification_id: Required[Annotated[str, PropertyInfo(alias="notificationId")]]

    elements: Required[Iterable[Element]]
    """Elements with locale-specific content overrides."""

    state: NotificationTemplateState
    """Template state. Defaults to `DRAFT`."""


class Element(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    """One element's translated fields.

    Send the element's `id` and only the fields its type localizes, never `type` or other structural fields, which the default content already sets. A text element localizes `content` and `elements`. An action localizes `content` and `href`. An image localizes `href` and `src`. A meta element localizes `title`. A channel localizes `elements` and `raw`. Quote and html elements localize `content`. Columns, column and list elements localize `elements`. A list item localizes `content` and `elements`. Group, divider, jsonnet, partial and comment elements can't be localized.
    """

    id: Required[str]
    """Target element ID."""

    content: str
    """Localized text."""

    elements: Iterable[Dict[str, object]]
    """Localized child elements."""

    href: str
    """Localized link."""

    raw: Dict[str, object]
    """Localized raw channel content."""

    src: str
    """Localized image source."""

    title: str
    """Localized title, for a meta element."""
