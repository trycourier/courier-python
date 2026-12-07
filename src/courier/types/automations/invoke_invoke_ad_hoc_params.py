# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from ..._utils import PropertyInfo

__all__ = [
    "InvokeInvokeAdHocParams",
    "Automation",
    "AutomationStep",
    "AutomationStepAutomationDelayStep",
    "AutomationStepAutomationSendStep",
    "AutomationStepAutomationSendListStep",
    "AutomationStepAutomationSendListStepDataSource",
    "AutomationStepAutomationSendListStepDataSourceWebhook",
    "AutomationStepAutomationUpdateProfileStep",
    "AutomationStepAutomationCancelStep",
    "AutomationStepAutomationFetchDataStep",
    "AutomationStepAutomationFetchDataStepWebhook",
    "AutomationStepAutomationInvokeStep",
]


class InvokeInvokeAdHocParams(TypedDict, total=False):
    automation: Required[Automation]

    brand: Optional[str]

    data: Optional[Dict[str, object]]

    profile: Optional[Dict[str, object]]

    recipient: Optional[str]

    template: Optional[str]

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_idempotency_expiration: Annotated[str, PropertyInfo(alias="x-idempotency-expiration")]


_AutomationStepAutomationDelayStepReservedKeywords = TypedDict(
    "_AutomationStepAutomationDelayStepReservedKeywords",
    {
        "if": Optional[str],
    },
    total=False,
)


class AutomationStepAutomationDelayStep(_AutomationStepAutomationDelayStepReservedKeywords, total=False):
    action: Required[Literal["delay"]]

    duration: Optional[str]

    ref: Optional[str]
    """A name for this step, so later steps can read its data."""

    until: Optional[str]


_AutomationStepAutomationSendStepReservedKeywords = TypedDict(
    "_AutomationStepAutomationSendStepReservedKeywords",
    {
        "if": Optional[str],
    },
    total=False,
)


class AutomationStepAutomationSendStep(_AutomationStepAutomationSendStepReservedKeywords, total=False):
    action: Required[Literal["send"]]

    brand: Optional[str]

    data: Optional[Dict[str, object]]

    idempotency_expiry: Optional[str]
    """
    When the step's idempotency key expires, as a Unix epoch timestamp in seconds or
    an ISO 8601 date string.
    """

    idempotency_key: Optional[str]
    """
    An idempotency key for the send this step makes, so the step sends at most once
    for the key.
    """

    override: Optional[Dict[str, object]]
    """
    An object merged into the request Courier sends to the provider, to override
    properties or to use provider features Courier doesn't support natively.
    """

    profile: Optional[Dict[str, object]]

    recipient: Optional[str]

    ref: Optional[str]
    """A name for this step, so later steps can read its data."""

    template: Optional[str]


class AutomationStepAutomationSendListStepDataSourceWebhook(TypedDict, total=False):
    method: Required[Literal["GET", "POST", "PUT", "PATCH", "DELETE"]]

    url: Required[str]

    body: Optional[str]

    headers: Optional[Dict[str, str]]


class AutomationStepAutomationSendListStepDataSource(TypedDict, total=False):
    """Fetches data from a webhook for each subscriber before the send."""

    merge_strategy: Required[Literal["replace", "overwrite", "soft-merge", "none"]]

    webhook: Required[AutomationStepAutomationSendListStepDataSourceWebhook]


_AutomationStepAutomationSendListStepReservedKeywords = TypedDict(
    "_AutomationStepAutomationSendListStepReservedKeywords",
    {
        "if": Optional[str],
    },
    total=False,
)


class AutomationStepAutomationSendListStep(_AutomationStepAutomationSendListStepReservedKeywords, total=False):
    action: Required[Literal["send-list"]]

    list: Required[str]

    brand: Optional[str]

    data: Optional[Dict[str, object]]

    data_source: Optional[AutomationStepAutomationSendListStepDataSource]
    """Fetches data from a webhook for each subscriber before the send."""

    idempotency_expiry: Optional[str]
    """
    When the step's idempotency key expires, as a Unix epoch timestamp in seconds or
    an ISO 8601 date string.
    """

    idempotency_key: Optional[str]
    """
    An idempotency key for the send this step makes, so the step sends at most once
    for the key.
    """

    override: Optional[Dict[str, object]]
    """
    An object merged into the request Courier sends to the provider, to override
    properties or to use provider features Courier doesn't support natively.
    """

    ref: Optional[str]
    """A name for this step, so later steps can read its data."""

    skip_condition: Optional[str]
    """A boolean expression that skips the send when it is true."""

    template: Optional[str]
    """The notification template to send to each subscriber.

    Leave it out to use the `template` set on the automation invoke request.
    """


_AutomationStepAutomationUpdateProfileStepReservedKeywords = TypedDict(
    "_AutomationStepAutomationUpdateProfileStepReservedKeywords",
    {
        "if": Optional[str],
    },
    total=False,
)


class AutomationStepAutomationUpdateProfileStep(
    _AutomationStepAutomationUpdateProfileStepReservedKeywords, total=False
):
    action: Required[Literal["update-profile"]]

    profile: Required[Dict[str, object]]

    merge: Optional[Literal["none", "overwrite", "soft-merge", "replace"]]

    recipient_id: Optional[str]

    ref: Optional[str]
    """A name for this step, so later steps can read its data."""


_AutomationStepAutomationCancelStepReservedKeywords = TypedDict(
    "_AutomationStepAutomationCancelStepReservedKeywords",
    {
        "if": Optional[str],
    },
    total=False,
)


class AutomationStepAutomationCancelStep(_AutomationStepAutomationCancelStepReservedKeywords, total=False):
    action: Required[Literal["cancel"]]

    cancelation_token: Required[str]

    ref: Optional[str]
    """A name for this step, so later steps can read its data."""


class AutomationStepAutomationFetchDataStepWebhook(TypedDict, total=False):
    method: Required[Literal["GET", "POST", "PUT", "PATCH", "DELETE"]]

    url: Required[str]

    body: Optional[str]

    headers: Optional[Dict[str, str]]


_AutomationStepAutomationFetchDataStepReservedKeywords = TypedDict(
    "_AutomationStepAutomationFetchDataStepReservedKeywords",
    {
        "if": Optional[str],
    },
    total=False,
)


class AutomationStepAutomationFetchDataStep(_AutomationStepAutomationFetchDataStepReservedKeywords, total=False):
    action: Required[Literal["fetch-data"]]

    webhook: Required[AutomationStepAutomationFetchDataStepWebhook]

    merge_strategy: Optional[Literal["replace", "overwrite", "soft-merge"]]

    ref: Optional[str]
    """A name for this step, so later steps can read its data."""


_AutomationStepAutomationInvokeStepReservedKeywords = TypedDict(
    "_AutomationStepAutomationInvokeStepReservedKeywords",
    {
        "if": Optional[str],
    },
    total=False,
)


class AutomationStepAutomationInvokeStep(_AutomationStepAutomationInvokeStepReservedKeywords, total=False):
    action: Required[Literal["invoke"]]

    template: Required[str]

    ref: Optional[str]
    """A name for this step, so later steps can read its data."""


AutomationStep: TypeAlias = Union[
    AutomationStepAutomationDelayStep,
    AutomationStepAutomationSendStep,
    AutomationStepAutomationSendListStep,
    AutomationStepAutomationUpdateProfileStep,
    AutomationStepAutomationCancelStep,
    AutomationStepAutomationFetchDataStep,
    AutomationStepAutomationInvokeStep,
]


class Automation(TypedDict, total=False):
    steps: Required[Iterable[AutomationStep]]

    cancelation_token: Optional[str]
