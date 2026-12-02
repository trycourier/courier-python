# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["BulkCreateJobParams"]


class BulkCreateJobParams(TypedDict, total=False):
    message: Required["InboundBulkMessageParam"]
    """The message every user in the job gets.

    By default the job sends the template that `event` maps to, to each user's
    `recipient`. Set `message` instead to send a send-style message (a `template` or
    `content`) to each user's `to`. `event` is still required then, but ignored.
    """


from .inbound_bulk_message_param import InboundBulkMessageParam
