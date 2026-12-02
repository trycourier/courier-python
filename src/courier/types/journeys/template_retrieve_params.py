# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["TemplateRetrieveParams"]


class TemplateRetrieveParams(TypedDict, total=False):
    template_id: Required[Annotated[str, PropertyInfo(alias="templateId")]]

    version: str
    """Version to retrieve.

    One of "draft", "published", or a version string like "v001". Defaults to
    "published", so a template that was never published needs "draft".
    """
