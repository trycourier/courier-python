# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["TemplatePublishParams"]


class TemplatePublishParams(TypedDict, total=False):
    tenant_id: Required[str]

    version: str
    """
    The version of the template to publish: "latest", or a version string, which is
    "v" followed by an ISO 8601 timestamp (e.g., "v2026-11-20T15:04:05.123Z"). If
    not provided, defaults to "latest".
    """
