# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["BulkRetrieveJobResponse", "Job"]


class Job(BaseModel):
    definition: "InboundBulkMessage"
    """The message every user in the job gets.

    By default the job sends the template that `event` maps to, to each user's
    `recipient`. Set `message` instead to send a send-style message (a `template` or
    `content`) to each user's `to`. `event` is still required then, but ignored.
    """

    enqueued: int

    failures: int

    received: int

    status: Literal["CREATED", "PROCESSING", "COMPLETED", "ERROR"]


class BulkRetrieveJobResponse(BaseModel):
    job: Job


from .inbound_bulk_message import InboundBulkMessage
