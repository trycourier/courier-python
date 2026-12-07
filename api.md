# Shared Types

```python
from courier.types import (
    AirshipProfile,
    AirshipProfileAudience,
    Alignment,
    Apn,
    AudienceFilter,
    AudienceFilterConfig,
    AudienceRecipient,
    AwsSns,
    Channel,
    ChannelClassification,
    ChannelMetadata,
    ChannelPreference,
    DeviceType,
    Discord,
    ElementalActionNode,
    ElementalActionNodeWithType,
    ElementalBaseNode,
    ElementalChannelNode,
    ElementalChannelNodeWithType,
    ElementalContent,
    ElementalContentSugar,
    ElementalDividerNode,
    ElementalDividerNodeWithType,
    ElementalHTMLNode,
    ElementalHTMLNodeWithType,
    ElementalImageNode,
    ElementalImageNodeWithType,
    ElementalListItemNode,
    ElementalListNode,
    ElementalListNodeWithType,
    ElementalMetaNode,
    ElementalMetaNodeWithType,
    ElementalNode,
    ElementalNodeNonChannel,
    ElementalQuoteNode,
    ElementalQuoteNodeWithType,
    ElementalTextContent,
    ElementalTextNode,
    ElementalTextNodeWithType,
    Expo,
    FilterConfig,
    FilterValue,
    Intercom,
    IntercomRecipient,
    ListFilter,
    ListPatternRecipient,
    ListRecipient,
    Locales,
    MessageChannels,
    MessageContext,
    MessageProviders,
    MessageProvidersType,
    MessageRouting,
    MessageRoutingChannel,
    Metadata,
    MsTeams,
    MsTeamsBaseProperties,
    MsTeamsRecipient,
    MultipleTokens,
    NotificationPreferenceDetails,
    Pagerduty,
    PagerdutyRecipient,
    Paging,
    Preference,
    PreferenceStatus,
    RecipientPreferences,
    Rule,
    SendDirectMessage,
    SendToChannel,
    SendToMsTeamsChannelID,
    SendToMsTeamsChannelName,
    SendToMsTeamsConversationID,
    SendToMsTeamsEmail,
    SendToMsTeamsUserID,
    SendToSlackChannel,
    SendToSlackEmail,
    SendToSlackUserID,
    Slack,
    SlackBaseProperties,
    SlackRecipient,
    TextStyle,
    Timeouts,
    Token,
    UserProfile,
    UserProfileFirebaseToken,
    UserRecipient,
    Utm,
    WebhookAuthMode,
    WebhookAuthentication,
    WebhookMethod,
    WebhookProfile,
    WebhookProfileType,
    WebhookRecipient,
)
```

# Send

Types:

```python
from courier.types import SendMessageResponse
```

Methods:

- <code title="post /send">client.send.<a href="./src/courier/resources/send.py">message</a>(\*\*<a href="src/courier/types/send_message_params.py">params</a>) -> <a href="./src/courier/types/send_message_response.py">SendMessageResponse</a></code>

# Audiences

Types:

```python
from courier.types import (
    Audience,
    AudienceUpdateResponse,
    AudienceListResponse,
    AudienceListMembersResponse,
)
```

Methods:

- <code title="get /audiences/{audience_id}">client.audiences.<a href="./src/courier/resources/audiences.py">retrieve</a>(audience_id) -> <a href="./src/courier/types/audience.py">Audience</a></code>
- <code title="put /audiences/{audience_id}">client.audiences.<a href="./src/courier/resources/audiences.py">update</a>(audience_id, \*\*<a href="src/courier/types/audience_update_params.py">params</a>) -> <a href="./src/courier/types/audience_update_response.py">AudienceUpdateResponse</a></code>
- <code title="get /audiences">client.audiences.<a href="./src/courier/resources/audiences.py">list</a>(\*\*<a href="src/courier/types/audience_list_params.py">params</a>) -> <a href="./src/courier/types/audience_list_response.py">AudienceListResponse</a></code>
- <code title="delete /audiences/{audience_id}">client.audiences.<a href="./src/courier/resources/audiences.py">delete</a>(audience_id) -> None</code>
- <code title="get /audiences/{audience_id}/members">client.audiences.<a href="./src/courier/resources/audiences.py">list_members</a>(audience_id, \*\*<a href="src/courier/types/audience_list_members_params.py">params</a>) -> <a href="./src/courier/types/audience_list_members_response.py">AudienceListMembersResponse</a></code>

# Providers

Types:

```python
from courier.types import Provider, ProvidersCatalogEntry, ProviderListResponse
```

Methods:

- <code title="post /providers">client.providers.<a href="./src/courier/resources/providers/providers.py">create</a>(\*\*<a href="src/courier/types/provider_create_params.py">params</a>) -> <a href="./src/courier/types/provider.py">Provider</a></code>
- <code title="get /providers/{id}">client.providers.<a href="./src/courier/resources/providers/providers.py">retrieve</a>(id) -> <a href="./src/courier/types/provider.py">Provider</a></code>
- <code title="put /providers/{id}">client.providers.<a href="./src/courier/resources/providers/providers.py">update</a>(id, \*\*<a href="src/courier/types/provider_update_params.py">params</a>) -> <a href="./src/courier/types/provider.py">Provider</a></code>
- <code title="get /providers">client.providers.<a href="./src/courier/resources/providers/providers.py">list</a>(\*\*<a href="src/courier/types/provider_list_params.py">params</a>) -> <a href="./src/courier/types/provider_list_response.py">ProviderListResponse</a></code>
- <code title="delete /providers/{id}">client.providers.<a href="./src/courier/resources/providers/providers.py">delete</a>(id) -> None</code>
- <code title="patch /providers/{id}">client.providers.<a href="./src/courier/resources/providers/providers.py">patch</a>(id, \*\*<a href="src/courier/types/provider_patch_params.py">params</a>) -> <a href="./src/courier/types/provider.py">Provider</a></code>

## Catalog

Types:

```python
from courier.types.providers import CatalogListResponse
```

Methods:

- <code title="get /providers/catalog">client.providers.catalog.<a href="./src/courier/resources/providers/catalog.py">list</a>(\*\*<a href="src/courier/types/providers/catalog_list_params.py">params</a>) -> <a href="./src/courier/types/providers/catalog_list_response.py">CatalogListResponse</a></code>

# AuditEvents

Types:

```python
from courier.types import AuditEvent, AuditEventListResponse
```

Methods:

- <code title="get /audit-events/{audit-event-id}">client.audit_events.<a href="./src/courier/resources/audit_events.py">retrieve</a>(audit_event_id) -> <a href="./src/courier/types/audit_event.py">AuditEvent</a></code>
- <code title="get /audit-events">client.audit_events.<a href="./src/courier/resources/audit_events.py">list</a>(\*\*<a href="src/courier/types/audit_event_list_params.py">params</a>) -> <a href="./src/courier/types/audit_event_list_response.py">AuditEventListResponse</a></code>

# Auth

Types:

```python
from courier.types import AuthIssueTokenResponse
```

Methods:

- <code title="post /auth/issue-token">client.auth.<a href="./src/courier/resources/auth.py">issue_token</a>(\*\*<a href="src/courier/types/auth_issue_token_params.py">params</a>) -> <a href="./src/courier/types/auth_issue_token_response.py">AuthIssueTokenResponse</a></code>

# Automations

Types:

```python
from courier.types import (
    AutomationInvokeResponse,
    AutomationRunListItem,
    AutomationRunListResponse,
    AutomationRunStep,
    AutomationRunStepsResponse,
    AutomationTemplate,
    AutomationTemplateListResponse,
)
```

Methods:

- <code title="get /automations">client.automations.<a href="./src/courier/resources/automations/automations.py">list</a>(\*\*<a href="src/courier/types/automation_list_params.py">params</a>) -> <a href="./src/courier/types/automation_template_list_response.py">AutomationTemplateListResponse</a></code>

## Invoke

Methods:

- <code title="post /automations/invoke">client.automations.invoke.<a href="./src/courier/resources/automations/invoke.py">invoke_ad_hoc</a>(\*\*<a href="src/courier/types/automations/invoke_invoke_ad_hoc_params.py">params</a>) -> <a href="./src/courier/types/automation_invoke_response.py">AutomationInvokeResponse</a></code>
- <code title="post /automations/{templateId}/invoke">client.automations.invoke.<a href="./src/courier/resources/automations/invoke.py">invoke_by_template</a>(template_id, \*\*<a href="src/courier/types/automations/invoke_invoke_by_template_params.py">params</a>) -> <a href="./src/courier/types/automation_invoke_response.py">AutomationInvokeResponse</a></code>

## Runs

Methods:

- <code title="get /automations/runs">client.automations.runs.<a href="./src/courier/resources/automations/runs.py">list</a>(\*\*<a href="src/courier/types/automations/run_list_params.py">params</a>) -> <a href="./src/courier/types/automation_run_list_response.py">AutomationRunListResponse</a></code>
- <code title="get /automations/runs/{id}/steps">client.automations.runs.<a href="./src/courier/resources/automations/runs.py">list_steps</a>(id) -> <a href="./src/courier/types/automation_run_steps_response.py">AutomationRunStepsResponse</a></code>

# Journeys

Types:

```python
from courier.types import (
    CancelJourneyRequest,
    CancelJourneyResponse,
    CreateJourneyRequest,
    Journey,
    JourneyAINode,
    JourneyAPIInvokeTriggerNode,
    JourneyAudienceTriggerNode,
    JourneyConditionAtom,
    JourneyConditionGroup,
    JourneyConditionNestedGroup,
    JourneyConditionsField,
    JourneyDelayDurationNode,
    JourneyDelayUntilNode,
    JourneyExitNode,
    JourneyExperiment,
    JourneyExperimentVariant,
    JourneyFetchGetDeleteNode,
    JourneyFetchPostPutNode,
    JourneyMergeStrategy,
    JourneyNode,
    JourneyPublishRequest,
    JourneyResponse,
    JourneyRun,
    JourneyRunListItem,
    JourneyRunListResponse,
    JourneyRunResponse,
    JourneyRunStep,
    JourneyRunStepsResponse,
    JourneySegmentTriggerNode,
    JourneySendNode,
    JourneySendNodeToMsTeams,
    JourneySendNodeToSlack,
    JourneySendNodeToSlackChannel,
    JourneySendNodeToSlackEmail,
    JourneySendNodeToSlackUserID,
    JourneyState,
    JourneyTemplateCreateRequest,
    JourneyTemplateGetResponse,
    JourneyTemplateListResponse,
    JourneyTemplatePublishRequest,
    JourneyTemplateReplaceRequest,
    JourneyTemplateSummary,
    JourneyThrottleDynamicNode,
    JourneyThrottleStaticNode,
    JourneyVersionItem,
    JourneyVersionsListResponse,
    JourneyWebhookTriggerNode,
    JourneysInvokeRequest,
    JourneysInvokeResponse,
    JourneysListResponse,
)
```

Methods:

- <code title="post /journeys">client.journeys.<a href="./src/courier/resources/journeys/journeys.py">create</a>(\*\*<a href="src/courier/types/journey_create_params.py">params</a>) -> <a href="./src/courier/types/journey_response.py">JourneyResponse</a></code>
- <code title="get /journeys/{templateId}">client.journeys.<a href="./src/courier/resources/journeys/journeys.py">retrieve</a>(template_id, \*\*<a href="src/courier/types/journey_retrieve_params.py">params</a>) -> <a href="./src/courier/types/journey_response.py">JourneyResponse</a></code>
- <code title="get /journeys">client.journeys.<a href="./src/courier/resources/journeys/journeys.py">list</a>(\*\*<a href="src/courier/types/journey_list_params.py">params</a>) -> <a href="./src/courier/types/journeys_list_response.py">JourneysListResponse</a></code>
- <code title="delete /journeys/{templateId}">client.journeys.<a href="./src/courier/resources/journeys/journeys.py">archive</a>(template_id) -> None</code>
- <code title="post /journeys/cancel">client.journeys.<a href="./src/courier/resources/journeys/journeys.py">cancel</a>(\*\*<a href="src/courier/types/journey_cancel_params.py">params</a>) -> <a href="./src/courier/types/cancel_journey_response.py">CancelJourneyResponse</a></code>
- <code title="post /journeys/{templateId}/invoke">client.journeys.<a href="./src/courier/resources/journeys/journeys.py">invoke</a>(template_id, \*\*<a href="src/courier/types/journey_invoke_params.py">params</a>) -> <a href="./src/courier/types/journeys_invoke_response.py">JourneysInvokeResponse</a></code>
- <code title="get /journeys/{templateId}/versions">client.journeys.<a href="./src/courier/resources/journeys/journeys.py">list_versions</a>(template_id) -> <a href="./src/courier/types/journey_versions_list_response.py">JourneyVersionsListResponse</a></code>
- <code title="post /journeys/{templateId}/publish">client.journeys.<a href="./src/courier/resources/journeys/journeys.py">publish</a>(template_id, \*\*<a href="src/courier/types/journey_publish_params.py">params</a>) -> <a href="./src/courier/types/journey_response.py">JourneyResponse</a></code>
- <code title="put /journeys/{templateId}">client.journeys.<a href="./src/courier/resources/journeys/journeys.py">replace</a>(template_id, \*\*<a href="src/courier/types/journey_replace_params.py">params</a>) -> <a href="./src/courier/types/journey_response.py">JourneyResponse</a></code>

## Templates

Methods:

- <code title="post /journeys/{templateId}/templates">client.journeys.templates.<a href="./src/courier/resources/journeys/templates.py">create</a>(template_id, \*\*<a href="src/courier/types/journeys/template_create_params.py">params</a>) -> <a href="./src/courier/types/journey_template_get_response.py">JourneyTemplateGetResponse</a></code>
- <code title="get /journeys/{templateId}/templates/{notificationId}">client.journeys.templates.<a href="./src/courier/resources/journeys/templates.py">retrieve</a>(notification_id, \*, template_id, \*\*<a href="src/courier/types/journeys/template_retrieve_params.py">params</a>) -> <a href="./src/courier/types/journey_template_get_response.py">JourneyTemplateGetResponse</a></code>
- <code title="get /journeys/{templateId}/templates">client.journeys.templates.<a href="./src/courier/resources/journeys/templates.py">list</a>(template_id, \*\*<a href="src/courier/types/journeys/template_list_params.py">params</a>) -> <a href="./src/courier/types/journey_template_list_response.py">JourneyTemplateListResponse</a></code>
- <code title="delete /journeys/{templateId}/templates/{notificationId}">client.journeys.templates.<a href="./src/courier/resources/journeys/templates.py">archive</a>(notification_id, \*, template_id) -> None</code>
- <code title="get /journeys/{templateId}/templates/{notificationId}/versions">client.journeys.templates.<a href="./src/courier/resources/journeys/templates.py">list_versions</a>(notification_id, \*, template_id) -> <a href="./src/courier/types/notification_template_version_list_response.py">NotificationTemplateVersionListResponse</a></code>
- <code title="post /journeys/{templateId}/templates/{notificationId}/publish">client.journeys.templates.<a href="./src/courier/resources/journeys/templates.py">publish</a>(notification_id, \*, template_id, \*\*<a href="src/courier/types/journeys/template_publish_params.py">params</a>) -> None</code>
- <code title="put /journeys/{templateId}/templates/{notificationId}/content">client.journeys.templates.<a href="./src/courier/resources/journeys/templates.py">put_content</a>(notification_id, \*, template_id, \*\*<a href="src/courier/types/journeys/template_put_content_params.py">params</a>) -> <a href="./src/courier/types/notification_content_mutation_response.py">NotificationContentMutationResponse</a></code>
- <code title="put /journeys/{templateId}/templates/{notificationId}/locales/{localeId}">client.journeys.templates.<a href="./src/courier/resources/journeys/templates.py">put_locale</a>(locale_id, \*, template_id, notification_id, \*\*<a href="src/courier/types/journeys/template_put_locale_params.py">params</a>) -> <a href="./src/courier/types/notification_content_mutation_response.py">NotificationContentMutationResponse</a></code>
- <code title="put /journeys/{templateId}/templates/{notificationId}">client.journeys.templates.<a href="./src/courier/resources/journeys/templates.py">replace</a>(notification_id, \*, template_id, \*\*<a href="src/courier/types/journeys/template_replace_params.py">params</a>) -> <a href="./src/courier/types/journey_template_get_response.py">JourneyTemplateGetResponse</a></code>
- <code title="get /journeys/{templateId}/templates/{notificationId}/content">client.journeys.templates.<a href="./src/courier/resources/journeys/templates.py">retrieve_content</a>(notification_id, \*, template_id, \*\*<a href="src/courier/types/journeys/template_retrieve_content_params.py">params</a>) -> <a href="./src/courier/types/notification_content_get_response.py">NotificationContentGetResponse</a></code>

## Runs

Methods:

- <code title="get /journeys/runs/{run_id}">client.journeys.runs.<a href="./src/courier/resources/journeys/runs.py">retrieve</a>(run_id) -> <a href="./src/courier/types/journey_run_response.py">JourneyRunResponse</a></code>
- <code title="get /journeys/runs">client.journeys.runs.<a href="./src/courier/resources/journeys/runs.py">list</a>(\*\*<a href="src/courier/types/journeys/run_list_params.py">params</a>) -> <a href="./src/courier/types/journey_run_list_response.py">JourneyRunListResponse</a></code>
- <code title="get /journeys/runs/{run_id}/steps">client.journeys.runs.<a href="./src/courier/resources/journeys/runs.py">list_steps</a>(run_id) -> <a href="./src/courier/types/journey_run_steps_response.py">JourneyRunStepsResponse</a></code>

# Broadcasts

Types:

```python
from courier.types import (
    Broadcast,
    BroadcastListResponse,
    BroadcastSchedule,
    CreateBroadcastRequest,
    ScheduleBroadcastRequest,
    SendBroadcastRequest,
    UpdateBroadcastRequest,
)
```

Methods:

- <code title="post /broadcasts">client.broadcasts.<a href="./src/courier/resources/broadcasts.py">create</a>(\*\*<a href="src/courier/types/broadcast_create_params.py">params</a>) -> <a href="./src/courier/types/broadcast.py">Broadcast</a></code>
- <code title="get /broadcasts/{broadcastId}">client.broadcasts.<a href="./src/courier/resources/broadcasts.py">retrieve</a>(broadcast_id) -> <a href="./src/courier/types/broadcast.py">Broadcast</a></code>
- <code title="put /broadcasts/{broadcastId}">client.broadcasts.<a href="./src/courier/resources/broadcasts.py">update</a>(broadcast_id, \*\*<a href="src/courier/types/broadcast_update_params.py">params</a>) -> <a href="./src/courier/types/broadcast.py">Broadcast</a></code>
- <code title="get /broadcasts">client.broadcasts.<a href="./src/courier/resources/broadcasts.py">list</a>(\*\*<a href="src/courier/types/broadcast_list_params.py">params</a>) -> <a href="./src/courier/types/broadcast_list_response.py">BroadcastListResponse</a></code>
- <code title="delete /broadcasts/{broadcastId}">client.broadcasts.<a href="./src/courier/resources/broadcasts.py">archive</a>(broadcast_id) -> <a href="./src/courier/types/broadcast.py">Broadcast</a></code>
- <code title="post /broadcasts/{broadcastId}/cancel">client.broadcasts.<a href="./src/courier/resources/broadcasts.py">cancel</a>(broadcast_id) -> <a href="./src/courier/types/broadcast.py">Broadcast</a></code>
- <code title="post /broadcasts/{broadcastId}/duplicate">client.broadcasts.<a href="./src/courier/resources/broadcasts.py">duplicate</a>(broadcast_id) -> <a href="./src/courier/types/broadcast.py">Broadcast</a></code>
- <code title="put /broadcasts/{broadcastId}/content">client.broadcasts.<a href="./src/courier/resources/broadcasts.py">put_content</a>(broadcast_id, \*\*<a href="src/courier/types/broadcast_put_content_params.py">params</a>) -> <a href="./src/courier/types/notification_content_mutation_response.py">NotificationContentMutationResponse</a></code>
- <code title="get /broadcasts/{broadcastId}/content">client.broadcasts.<a href="./src/courier/resources/broadcasts.py">retrieve_content</a>(broadcast_id, \*\*<a href="src/courier/types/broadcast_retrieve_content_params.py">params</a>) -> <a href="./src/courier/types/notification_content_get_response.py">NotificationContentGetResponse</a></code>
- <code title="post /broadcasts/{broadcastId}/schedule">client.broadcasts.<a href="./src/courier/resources/broadcasts.py">schedule</a>(broadcast_id, \*\*<a href="src/courier/types/broadcast_schedule_params.py">params</a>) -> <a href="./src/courier/types/broadcast.py">Broadcast</a></code>
- <code title="post /broadcasts/{broadcastId}/send">client.broadcasts.<a href="./src/courier/resources/broadcasts.py">send</a>(broadcast_id, \*\*<a href="src/courier/types/broadcast_send_params.py">params</a>) -> <a href="./src/courier/types/broadcast.py">Broadcast</a></code>

# Previews

Types:

```python
from courier.types import (
    CreateDeviceSetRequest,
    DeviceSet,
    DeviceSetListResponse,
    PreviewDevice,
    PreviewDeviceListResponse,
)
```

Methods:

- <code title="delete /previews/device-sets/{deviceSetId}">client.previews.<a href="./src/courier/resources/previews.py">archive_device_set</a>(device_set_id) -> <a href="./src/courier/types/device_set.py">DeviceSet</a></code>
- <code title="post /previews/device-sets">client.previews.<a href="./src/courier/resources/previews.py">create_device_set</a>(\*\*<a href="src/courier/types/preview_create_device_set_params.py">params</a>) -> <a href="./src/courier/types/device_set.py">DeviceSet</a></code>
- <code title="get /previews/device-sets">client.previews.<a href="./src/courier/resources/previews.py">list_device_sets</a>() -> <a href="./src/courier/types/device_set_list_response.py">DeviceSetListResponse</a></code>
- <code title="get /previews/devices">client.previews.<a href="./src/courier/resources/previews.py">list_devices</a>() -> <a href="./src/courier/types/preview_device_list_response.py">PreviewDeviceListResponse</a></code>
- <code title="get /previews/device-sets/{deviceSetId}">client.previews.<a href="./src/courier/resources/previews.py">retrieve_device_set</a>(device_set_id) -> <a href="./src/courier/types/device_set.py">DeviceSet</a></code>
- <code title="put /previews/device-sets/{deviceSetId}">client.previews.<a href="./src/courier/resources/previews.py">update_device_set</a>(device_set_id, \*\*<a href="src/courier/types/preview_update_device_set_params.py">params</a>) -> <a href="./src/courier/types/device_set.py">DeviceSet</a></code>

# Bulk

Types:

```python
from courier.types import (
    InboundBulkMessage,
    InboundBulkMessageUser,
    BulkCreateJobResponse,
    BulkListUsersResponse,
    BulkRetrieveJobResponse,
)
```

Methods:

- <code title="post /bulk/{job_id}">client.bulk.<a href="./src/courier/resources/bulk.py">add_users</a>(job_id, \*\*<a href="src/courier/types/bulk_add_users_params.py">params</a>) -> None</code>
- <code title="post /bulk">client.bulk.<a href="./src/courier/resources/bulk.py">create_job</a>(\*\*<a href="src/courier/types/bulk_create_job_params.py">params</a>) -> <a href="./src/courier/types/bulk_create_job_response.py">BulkCreateJobResponse</a></code>
- <code title="get /bulk/{job_id}/users">client.bulk.<a href="./src/courier/resources/bulk.py">list_users</a>(job_id, \*\*<a href="src/courier/types/bulk_list_users_params.py">params</a>) -> <a href="./src/courier/types/bulk_list_users_response.py">BulkListUsersResponse</a></code>
- <code title="get /bulk/{job_id}">client.bulk.<a href="./src/courier/resources/bulk.py">retrieve_job</a>(job_id) -> <a href="./src/courier/types/bulk_retrieve_job_response.py">BulkRetrieveJobResponse</a></code>
- <code title="post /bulk/{job_id}/run">client.bulk.<a href="./src/courier/resources/bulk.py">run_job</a>(job_id) -> None</code>

# Brands

Types:

```python
from courier.types import (
    Brand,
    BrandColors,
    BrandSettings,
    BrandSettingsEmail,
    BrandSettingsInApp,
    BrandSnippet,
    BrandSnippets,
    BrandTemplate,
    EmailFooter,
    EmailHead,
    EmailHeader,
    Icons,
    Logo,
    WidgetBackground,
    BrandListResponse,
)
```

Methods:

- <code title="post /brands">client.brands.<a href="./src/courier/resources/brands.py">create</a>(\*\*<a href="src/courier/types/brand_create_params.py">params</a>) -> <a href="./src/courier/types/brand.py">Brand</a></code>
- <code title="get /brands/{brand_id}">client.brands.<a href="./src/courier/resources/brands.py">retrieve</a>(brand_id) -> <a href="./src/courier/types/brand.py">Brand</a></code>
- <code title="put /brands/{brand_id}">client.brands.<a href="./src/courier/resources/brands.py">update</a>(brand_id, \*\*<a href="src/courier/types/brand_update_params.py">params</a>) -> <a href="./src/courier/types/brand.py">Brand</a></code>
- <code title="get /brands">client.brands.<a href="./src/courier/resources/brands.py">list</a>(\*\*<a href="src/courier/types/brand_list_params.py">params</a>) -> <a href="./src/courier/types/brand_list_response.py">BrandListResponse</a></code>
- <code title="delete /brands/{brand_id}">client.brands.<a href="./src/courier/resources/brands.py">delete</a>(brand_id) -> None</code>

# Digests

Types:

```python
from courier.types import (
    DigestCategory,
    DigestDayOfWeek,
    DigestFrequency,
    DigestInstance,
    DigestInstanceListResponse,
    TopicDigestScheduleResponse,
)
```

## Schedules

Methods:

- <code title="get /digests/schedules/{schedule_id}/instances">client.digests.schedules.<a href="./src/courier/resources/digests/schedules.py">list_instances</a>(schedule_id, \*\*<a href="src/courier/types/digests/schedule_list_instances_params.py">params</a>) -> <a href="./src/courier/types/digest_instance_list_response.py">DigestInstanceListResponse</a></code>
- <code title="post /digests/schedules/{schedule_id}/trigger">client.digests.schedules.<a href="./src/courier/resources/digests/schedules.py">release</a>(schedule_id) -> None</code>

# Feedback

Types:

```python
from courier.types import FeedbackCreateResponse
```

Methods:

- <code title="post /feedback">client.feedback.<a href="./src/courier/resources/feedback.py">create</a>(\*\*<a href="src/courier/types/feedback_create_params.py">params</a>) -> <a href="./src/courier/types/feedback_create_response.py">FeedbackCreateResponse</a></code>

# Inbound

Types:

```python
from courier.types import InboundTrackEventResponse
```

Methods:

- <code title="post /inbound/courier">client.inbound.<a href="./src/courier/resources/inbound.py">track_event</a>(\*\*<a href="src/courier/types/inbound_track_event_params.py">params</a>) -> <a href="./src/courier/types/inbound_track_event_response.py">InboundTrackEventResponse</a></code>

# Lists

Types:

```python
from courier.types import PutSubscriptionsRecipient, SubscriptionList, ListListResponse
```

Methods:

- <code title="get /lists/{list_id}">client.lists.<a href="./src/courier/resources/lists/lists.py">retrieve</a>(list_id) -> <a href="./src/courier/types/subscription_list.py">SubscriptionList</a></code>
- <code title="put /lists/{list_id}">client.lists.<a href="./src/courier/resources/lists/lists.py">update</a>(list_id, \*\*<a href="src/courier/types/list_update_params.py">params</a>) -> None</code>
- <code title="get /lists">client.lists.<a href="./src/courier/resources/lists/lists.py">list</a>(\*\*<a href="src/courier/types/list_list_params.py">params</a>) -> <a href="./src/courier/types/list_list_response.py">ListListResponse</a></code>
- <code title="delete /lists/{list_id}">client.lists.<a href="./src/courier/resources/lists/lists.py">delete</a>(list_id) -> None</code>
- <code title="put /lists/{list_id}/restore">client.lists.<a href="./src/courier/resources/lists/lists.py">restore</a>(list_id) -> None</code>

## Subscriptions

Types:

```python
from courier.types.lists import SubscriptionListResponse
```

Methods:

- <code title="get /lists/{list_id}/subscriptions">client.lists.subscriptions.<a href="./src/courier/resources/lists/subscriptions.py">list</a>(list_id, \*\*<a href="src/courier/types/lists/subscription_list_params.py">params</a>) -> <a href="./src/courier/types/lists/subscription_list_response.py">SubscriptionListResponse</a></code>
- <code title="post /lists/{list_id}/subscriptions">client.lists.subscriptions.<a href="./src/courier/resources/lists/subscriptions.py">add</a>(list_id, \*\*<a href="src/courier/types/lists/subscription_add_params.py">params</a>) -> None</code>
- <code title="put /lists/{list_id}/subscriptions">client.lists.subscriptions.<a href="./src/courier/resources/lists/subscriptions.py">subscribe</a>(list_id, \*\*<a href="src/courier/types/lists/subscription_subscribe_params.py">params</a>) -> None</code>
- <code title="put /lists/{list_id}/subscriptions/{user_id}">client.lists.subscriptions.<a href="./src/courier/resources/lists/subscriptions.py">subscribe_user</a>(user_id, \*, list_id, \*\*<a href="src/courier/types/lists/subscription_subscribe_user_params.py">params</a>) -> None</code>
- <code title="delete /lists/{list_id}/subscriptions/{user_id}">client.lists.subscriptions.<a href="./src/courier/resources/lists/subscriptions.py">unsubscribe_user</a>(user_id, \*, list_id) -> None</code>

# Messages

Types:

```python
from courier.types import (
    MessageDetails,
    MessageRetrieveResponse,
    MessageListResponse,
    MessageContentResponse,
    MessageHistoryResponse,
    MessageResendResponse,
)
```

Methods:

- <code title="get /messages/{message_id}">client.messages.<a href="./src/courier/resources/messages.py">retrieve</a>(message_id) -> <a href="./src/courier/types/message_retrieve_response.py">MessageRetrieveResponse</a></code>
- <code title="get /messages">client.messages.<a href="./src/courier/resources/messages.py">list</a>(\*\*<a href="src/courier/types/message_list_params.py">params</a>) -> <a href="./src/courier/types/message_list_response.py">MessageListResponse</a></code>
- <code title="post /messages/{message_id}/cancel">client.messages.<a href="./src/courier/resources/messages.py">cancel</a>(message_id) -> <a href="./src/courier/types/message_details.py">MessageDetails</a></code>
- <code title="get /messages/{message_id}/output">client.messages.<a href="./src/courier/resources/messages.py">content</a>(message_id) -> <a href="./src/courier/types/message_content_response.py">MessageContentResponse</a></code>
- <code title="get /messages/{message_id}/history">client.messages.<a href="./src/courier/resources/messages.py">history</a>(message_id, \*\*<a href="src/courier/types/message_history_params.py">params</a>) -> <a href="./src/courier/types/message_history_response.py">MessageHistoryResponse</a></code>
- <code title="post /messages/{message_id}/resend">client.messages.<a href="./src/courier/resources/messages.py">resend</a>(message_id) -> <a href="./src/courier/types/message_resend_response.py">MessageResendResponse</a></code>

# Requests

Methods:

- <code title="put /requests/{request_id}/archive">client.requests.<a href="./src/courier/resources/requests.py">archive</a>(request_id) -> None</code>

# Notifications

Types:

```python
from courier.types import (
    BaseCheck,
    Check,
    ElementWithChecksums,
    NotificationContentGetResponse,
    NotificationContentMutationResponse,
    NotificationContentPutRequest,
    NotificationElementPutRequest,
    NotificationGetContent,
    NotificationLocalePutRequest,
    NotificationMetricsResponse,
    NotificationTemplateAlias,
    NotificationTemplateContent,
    NotificationTemplateCreateRequest,
    NotificationTemplateEmail,
    NotificationTemplatePayload,
    NotificationTemplatePublishRequest,
    NotificationTemplateResponse,
    NotificationTemplateState,
    NotificationTemplateSummary,
    NotificationTemplateUpdateRequest,
    NotificationTemplateVersionListResponse,
    NotificationTemplateWritePayload,
    VersionNode,
    NotificationListResponse,
    NotificationRetrieveContentResponse,
)
```

Methods:

- <code title="post /notifications">client.notifications.<a href="./src/courier/resources/notifications/notifications.py">create</a>(\*\*<a href="src/courier/types/notification_create_params.py">params</a>) -> <a href="./src/courier/types/notification_template_response.py">NotificationTemplateResponse</a></code>
- <code title="get /notifications/{id}">client.notifications.<a href="./src/courier/resources/notifications/notifications.py">retrieve</a>(id, \*\*<a href="src/courier/types/notification_retrieve_params.py">params</a>) -> <a href="./src/courier/types/notification_template_response.py">NotificationTemplateResponse</a></code>
- <code title="get /notifications">client.notifications.<a href="./src/courier/resources/notifications/notifications.py">list</a>(\*\*<a href="src/courier/types/notification_list_params.py">params</a>) -> <a href="./src/courier/types/notification_list_response.py">NotificationListResponse</a></code>
- <code title="delete /notifications/{id}">client.notifications.<a href="./src/courier/resources/notifications/notifications.py">archive</a>(id) -> None</code>
- <code title="get /notifications/{id}/metrics">client.notifications.<a href="./src/courier/resources/notifications/notifications.py">get_metrics</a>(id, \*\*<a href="src/courier/types/notification_get_metrics_params.py">params</a>) -> <a href="./src/courier/types/notification_metrics_response.py">NotificationMetricsResponse</a></code>
- <code title="get /notifications/{id}/versions">client.notifications.<a href="./src/courier/resources/notifications/notifications.py">list_versions</a>(id, \*\*<a href="src/courier/types/notification_list_versions_params.py">params</a>) -> <a href="./src/courier/types/notification_template_version_list_response.py">NotificationTemplateVersionListResponse</a></code>
- <code title="post /notifications/{id}/publish">client.notifications.<a href="./src/courier/resources/notifications/notifications.py">publish</a>(id, \*\*<a href="src/courier/types/notification_publish_params.py">params</a>) -> None</code>
- <code title="put /notifications/{id}/content">client.notifications.<a href="./src/courier/resources/notifications/notifications.py">put_content</a>(id, \*\*<a href="src/courier/types/notification_put_content_params.py">params</a>) -> <a href="./src/courier/types/notification_content_mutation_response.py">NotificationContentMutationResponse</a></code>
- <code title="put /notifications/{id}/elements/{elementId}">client.notifications.<a href="./src/courier/resources/notifications/notifications.py">put_element</a>(element_id, \*, id, \*\*<a href="src/courier/types/notification_put_element_params.py">params</a>) -> <a href="./src/courier/types/notification_content_mutation_response.py">NotificationContentMutationResponse</a></code>
- <code title="put /notifications/{id}/locales/{localeId}">client.notifications.<a href="./src/courier/resources/notifications/notifications.py">put_locale</a>(locale_id, \*, id, \*\*<a href="src/courier/types/notification_put_locale_params.py">params</a>) -> <a href="./src/courier/types/notification_content_mutation_response.py">NotificationContentMutationResponse</a></code>
- <code title="put /notifications/{id}">client.notifications.<a href="./src/courier/resources/notifications/notifications.py">replace</a>(id, \*\*<a href="src/courier/types/notification_replace_params.py">params</a>) -> <a href="./src/courier/types/notification_template_response.py">NotificationTemplateResponse</a></code>
- <code title="get /notifications/{id}/content">client.notifications.<a href="./src/courier/resources/notifications/notifications.py">retrieve_content</a>(id, \*\*<a href="src/courier/types/notification_retrieve_content_params.py">params</a>) -> <a href="./src/courier/types/notification_retrieve_content_response.py">NotificationRetrieveContentResponse</a></code>

## Checks

Types:

```python
from courier.types.notifications import CheckUpdateResponse, CheckListResponse
```

Methods:

- <code title="put /notifications/{id}/{submissionId}/checks">client.notifications.checks.<a href="./src/courier/resources/notifications/checks.py">update</a>(submission_id, \*, id, \*\*<a href="src/courier/types/notifications/check_update_params.py">params</a>) -> <a href="./src/courier/types/notifications/check_update_response.py">CheckUpdateResponse</a></code>
- <code title="get /notifications/{id}/{submissionId}/checks">client.notifications.checks.<a href="./src/courier/resources/notifications/checks.py">list</a>(submission_id, \*, id) -> <a href="./src/courier/types/notifications/check_list_response.py">CheckListResponse</a></code>
- <code title="delete /notifications/{id}/{submissionId}/checks">client.notifications.checks.<a href="./src/courier/resources/notifications/checks.py">delete</a>(submission_id, \*, id) -> None</code>

## Previews

### Runs

Types:

```python
from courier.types.notifications.previews import (
    CreatePreviewRunRequest,
    PreviewResult,
    PreviewResultFailureReason,
    PreviewResultStatus,
    PreviewRun,
    PreviewRunDetail,
    PreviewRunFailureReason,
    PreviewRunListResponse,
    PreviewRunStatus,
)
```

Methods:

- <code title="post /notifications/{id}/previews/runs">client.notifications.previews.runs.<a href="./src/courier/resources/notifications/previews/runs.py">create</a>(id, \*\*<a href="src/courier/types/notifications/previews/run_create_params.py">params</a>) -> <a href="./src/courier/types/notifications/previews/preview_run.py">PreviewRun</a></code>
- <code title="get /notifications/{id}/previews/runs/{previewRunId}">client.notifications.previews.runs.<a href="./src/courier/resources/notifications/previews/runs.py">retrieve</a>(preview_run_id, \*, id) -> <a href="./src/courier/types/notifications/previews/preview_run_detail.py">PreviewRunDetail</a></code>
- <code title="get /notifications/{id}/previews/runs">client.notifications.previews.runs.<a href="./src/courier/resources/notifications/previews/runs.py">list</a>(id, \*\*<a href="src/courier/types/notifications/previews/run_list_params.py">params</a>) -> <a href="./src/courier/types/notifications/previews/preview_run_list_response.py">PreviewRunListResponse</a></code>

# RoutingStrategies

Types:

```python
from courier.types import (
    AssociatedNotificationListResponse,
    RoutingStrategyCreateRequest,
    RoutingStrategyGetResponse,
    RoutingStrategyListResponse,
    RoutingStrategyReplaceRequest,
    RoutingStrategySummary,
)
```

Methods:

- <code title="post /routing-strategies">client.routing_strategies.<a href="./src/courier/resources/routing_strategies.py">create</a>(\*\*<a href="src/courier/types/routing_strategy_create_params.py">params</a>) -> <a href="./src/courier/types/routing_strategy_get_response.py">RoutingStrategyGetResponse</a></code>
- <code title="get /routing-strategies/{id}">client.routing_strategies.<a href="./src/courier/resources/routing_strategies.py">retrieve</a>(id) -> <a href="./src/courier/types/routing_strategy_get_response.py">RoutingStrategyGetResponse</a></code>
- <code title="get /routing-strategies">client.routing_strategies.<a href="./src/courier/resources/routing_strategies.py">list</a>(\*\*<a href="src/courier/types/routing_strategy_list_params.py">params</a>) -> <a href="./src/courier/types/routing_strategy_list_response.py">RoutingStrategyListResponse</a></code>
- <code title="delete /routing-strategies/{id}">client.routing_strategies.<a href="./src/courier/resources/routing_strategies.py">archive</a>(id) -> None</code>
- <code title="get /routing-strategies/{id}/notifications">client.routing_strategies.<a href="./src/courier/resources/routing_strategies.py">list_notifications</a>(id, \*\*<a href="src/courier/types/routing_strategy_list_notifications_params.py">params</a>) -> <a href="./src/courier/types/associated_notification_list_response.py">AssociatedNotificationListResponse</a></code>
- <code title="put /routing-strategies/{id}">client.routing_strategies.<a href="./src/courier/resources/routing_strategies.py">replace</a>(id, \*\*<a href="src/courier/types/routing_strategy_replace_params.py">params</a>) -> <a href="./src/courier/types/routing_strategy_get_response.py">RoutingStrategyGetResponse</a></code>

# WorkspacePreferences

Types:

```python
from courier.types import (
    PreferenceChangeLogEntry,
    PreferenceChangeLogValue,
    PreferenceLogsListResponse,
    PublishPreferencesRequest,
    PublishPreferencesResponse,
    TopicDigestCategory,
    TopicDigestReleaseRequest,
    TopicDigestRequest,
    TopicDigestResponse,
    TopicDigestScheduleRequest,
    WorkspacePreferenceCreateRequest,
    WorkspacePreferenceGetResponse,
    WorkspacePreferenceListResponse,
    WorkspacePreferenceReplaceRequest,
    WorkspacePreferenceTopicCreateRequest,
    WorkspacePreferenceTopicGetResponse,
    WorkspacePreferenceTopicListResponse,
    WorkspacePreferenceTopicReplaceRequest,
)
```

Methods:

- <code title="post /preferences/sections">client.workspace_preferences.<a href="./src/courier/resources/workspace_preferences/workspace_preferences.py">create</a>(\*\*<a href="src/courier/types/workspace_preference_create_params.py">params</a>) -> <a href="./src/courier/types/workspace_preference_get_response.py">WorkspacePreferenceGetResponse</a></code>
- <code title="get /preferences/sections/{section_id}">client.workspace_preferences.<a href="./src/courier/resources/workspace_preferences/workspace_preferences.py">retrieve</a>(section_id) -> <a href="./src/courier/types/workspace_preference_get_response.py">WorkspacePreferenceGetResponse</a></code>
- <code title="get /preferences/sections">client.workspace_preferences.<a href="./src/courier/resources/workspace_preferences/workspace_preferences.py">list</a>() -> <a href="./src/courier/types/workspace_preference_list_response.py">WorkspacePreferenceListResponse</a></code>
- <code title="delete /preferences/sections/{section_id}">client.workspace_preferences.<a href="./src/courier/resources/workspace_preferences/workspace_preferences.py">archive</a>(section_id) -> None</code>
- <code title="get /preferences/logs">client.workspace_preferences.<a href="./src/courier/resources/workspace_preferences/workspace_preferences.py">list_logs</a>(\*\*<a href="src/courier/types/workspace_preference_list_logs_params.py">params</a>) -> <a href="./src/courier/types/preference_logs_list_response.py">PreferenceLogsListResponse</a></code>
- <code title="post /preferences/publish">client.workspace_preferences.<a href="./src/courier/resources/workspace_preferences/workspace_preferences.py">publish</a>(\*\*<a href="src/courier/types/workspace_preference_publish_params.py">params</a>) -> <a href="./src/courier/types/publish_preferences_response.py">PublishPreferencesResponse</a></code>
- <code title="put /preferences/sections/{section_id}">client.workspace_preferences.<a href="./src/courier/resources/workspace_preferences/workspace_preferences.py">replace</a>(section_id, \*\*<a href="src/courier/types/workspace_preference_replace_params.py">params</a>) -> <a href="./src/courier/types/workspace_preference_get_response.py">WorkspacePreferenceGetResponse</a></code>

## Topics

Methods:

- <code title="post /preferences/sections/{section_id}/topics">client.workspace_preferences.topics.<a href="./src/courier/resources/workspace_preferences/topics.py">create</a>(section_id, \*\*<a href="src/courier/types/workspace_preferences/topic_create_params.py">params</a>) -> <a href="./src/courier/types/workspace_preference_topic_get_response.py">WorkspacePreferenceTopicGetResponse</a></code>
- <code title="get /preferences/sections/{section_id}/topics/{topic_id}">client.workspace_preferences.topics.<a href="./src/courier/resources/workspace_preferences/topics.py">retrieve</a>(topic_id, \*, section_id) -> <a href="./src/courier/types/workspace_preference_topic_get_response.py">WorkspacePreferenceTopicGetResponse</a></code>
- <code title="get /preferences/sections/{section_id}/topics">client.workspace_preferences.topics.<a href="./src/courier/resources/workspace_preferences/topics.py">list</a>(section_id) -> <a href="./src/courier/types/workspace_preference_topic_list_response.py">WorkspacePreferenceTopicListResponse</a></code>
- <code title="delete /preferences/sections/{section_id}/topics/{topic_id}">client.workspace_preferences.topics.<a href="./src/courier/resources/workspace_preferences/topics.py">archive</a>(topic_id, \*, section_id) -> None</code>
- <code title="delete /preferences/sections/{section_id}/topics/{topic_id}/digest">client.workspace_preferences.topics.<a href="./src/courier/resources/workspace_preferences/topics.py">delete_digest</a>(topic_id, \*, section_id) -> None</code>
- <code title="post /preferences/sections/{section_id}/topics/{topic_id}/digest/release">client.workspace_preferences.topics.<a href="./src/courier/resources/workspace_preferences/topics.py">release_digest</a>(topic_id, \*, section_id, \*\*<a href="src/courier/types/workspace_preferences/topic_release_digest_params.py">params</a>) -> None</code>
- <code title="put /preferences/sections/{section_id}/topics/{topic_id}">client.workspace_preferences.topics.<a href="./src/courier/resources/workspace_preferences/topics.py">replace</a>(topic_id, \*, section_id, \*\*<a href="src/courier/types/workspace_preferences/topic_replace_params.py">params</a>) -> <a href="./src/courier/types/workspace_preference_topic_get_response.py">WorkspacePreferenceTopicGetResponse</a></code>

# Profiles

Types:

```python
from courier.types import (
    SubscribeToListsRequestItem,
    ProfileCreateResponse,
    ProfileRetrieveResponse,
    ProfileReplaceResponse,
)
```

Methods:

- <code title="post /profiles/{user_id}">client.profiles.<a href="./src/courier/resources/profiles/profiles.py">create</a>(user_id, \*\*<a href="src/courier/types/profile_create_params.py">params</a>) -> <a href="./src/courier/types/profile_create_response.py">ProfileCreateResponse</a></code>
- <code title="get /profiles/{user_id}">client.profiles.<a href="./src/courier/resources/profiles/profiles.py">retrieve</a>(user_id) -> <a href="./src/courier/types/profile_retrieve_response.py">ProfileRetrieveResponse</a></code>
- <code title="patch /profiles/{user_id}">client.profiles.<a href="./src/courier/resources/profiles/profiles.py">update</a>(user_id, \*\*<a href="src/courier/types/profile_update_params.py">params</a>) -> None</code>
- <code title="delete /profiles/{user_id}">client.profiles.<a href="./src/courier/resources/profiles/profiles.py">delete</a>(user_id) -> None</code>
- <code title="put /profiles/{user_id}">client.profiles.<a href="./src/courier/resources/profiles/profiles.py">replace</a>(user_id, \*\*<a href="src/courier/types/profile_replace_params.py">params</a>) -> <a href="./src/courier/types/profile_replace_response.py">ProfileReplaceResponse</a></code>

## Lists

Types:

```python
from courier.types.profiles import ListRetrieveResponse, ListDeleteResponse, ListSubscribeResponse
```

Methods:

- <code title="get /profiles/{user_id}/lists">client.profiles.lists.<a href="./src/courier/resources/profiles/lists.py">retrieve</a>(user_id, \*\*<a href="src/courier/types/profiles/list_retrieve_params.py">params</a>) -> <a href="./src/courier/types/profiles/list_retrieve_response.py">ListRetrieveResponse</a></code>
- <code title="delete /profiles/{user_id}/lists">client.profiles.lists.<a href="./src/courier/resources/profiles/lists.py">delete</a>(user_id) -> <a href="./src/courier/types/profiles/list_delete_response.py">ListDeleteResponse</a></code>
- <code title="post /profiles/{user_id}/lists">client.profiles.lists.<a href="./src/courier/resources/profiles/lists.py">subscribe</a>(user_id, \*\*<a href="src/courier/types/profiles/list_subscribe_params.py">params</a>) -> <a href="./src/courier/types/profiles/list_subscribe_response.py">ListSubscribeResponse</a></code>

# Tenants

Types:

```python
from courier.types import (
    BaseTemplateTenantAssociation,
    DefaultPreferences,
    PostTenantTemplatePublishRequest,
    PostTenantTemplatePublishResponse,
    PutTenantTemplateRequest,
    PutTenantTemplateResponse,
    SubscriptionTopicNew,
    Tenant,
    TenantAssociation,
    TenantTemplateInput,
    TenantListResponse,
    TenantListUsersResponse,
)
```

Methods:

- <code title="get /tenants/{tenant_id}">client.tenants.<a href="./src/courier/resources/tenants/tenants.py">retrieve</a>(tenant_id) -> <a href="./src/courier/types/tenant.py">Tenant</a></code>
- <code title="put /tenants/{tenant_id}">client.tenants.<a href="./src/courier/resources/tenants/tenants.py">update</a>(tenant_id, \*\*<a href="src/courier/types/tenant_update_params.py">params</a>) -> <a href="./src/courier/types/tenant.py">Tenant</a></code>
- <code title="get /tenants">client.tenants.<a href="./src/courier/resources/tenants/tenants.py">list</a>(\*\*<a href="src/courier/types/tenant_list_params.py">params</a>) -> <a href="./src/courier/types/tenant_list_response.py">TenantListResponse</a></code>
- <code title="delete /tenants/{tenant_id}">client.tenants.<a href="./src/courier/resources/tenants/tenants.py">delete</a>(tenant_id) -> None</code>
- <code title="get /tenants/{tenant_id}/users">client.tenants.<a href="./src/courier/resources/tenants/tenants.py">list_users</a>(tenant_id, \*\*<a href="src/courier/types/tenant_list_users_params.py">params</a>) -> <a href="./src/courier/types/tenant_list_users_response.py">TenantListUsersResponse</a></code>

## Preferences

### Items

Methods:

- <code title="put /tenants/{tenant_id}/default_preferences/items/{topic_id}">client.tenants.preferences.items.<a href="./src/courier/resources/tenants/preferences/items.py">update</a>(topic_id, \*, tenant_id, \*\*<a href="src/courier/types/tenants/preferences/item_update_params.py">params</a>) -> None</code>
- <code title="delete /tenants/{tenant_id}/default_preferences/items/{topic_id}">client.tenants.preferences.items.<a href="./src/courier/resources/tenants/preferences/items.py">delete</a>(topic_id, \*, tenant_id) -> None</code>

## Templates

Types:

```python
from courier.types.tenants import TemplateListResponse
```

Methods:

- <code title="get /tenants/{tenant_id}/templates/{template_id}">client.tenants.templates.<a href="./src/courier/resources/tenants/templates/templates.py">retrieve</a>(template_id, \*, tenant_id) -> <a href="./src/courier/types/base_template_tenant_association.py">BaseTemplateTenantAssociation</a></code>
- <code title="get /tenants/{tenant_id}/templates">client.tenants.templates.<a href="./src/courier/resources/tenants/templates/templates.py">list</a>(tenant_id, \*\*<a href="src/courier/types/tenants/template_list_params.py">params</a>) -> <a href="./src/courier/types/tenants/template_list_response.py">TemplateListResponse</a></code>
- <code title="delete /tenants/{tenant_id}/templates/{template_id}">client.tenants.templates.<a href="./src/courier/resources/tenants/templates/templates.py">delete</a>(template_id, \*, tenant_id) -> None</code>
- <code title="post /tenants/{tenant_id}/templates/{template_id}/publish">client.tenants.templates.<a href="./src/courier/resources/tenants/templates/templates.py">publish</a>(template_id, \*, tenant_id, \*\*<a href="src/courier/types/tenants/template_publish_params.py">params</a>) -> <a href="./src/courier/types/post_tenant_template_publish_response.py">PostTenantTemplatePublishResponse</a></code>
- <code title="put /tenants/{tenant_id}/templates/{template_id}">client.tenants.templates.<a href="./src/courier/resources/tenants/templates/templates.py">replace</a>(template_id, \*, tenant_id, \*\*<a href="src/courier/types/tenants/template_replace_params.py">params</a>) -> <a href="./src/courier/types/put_tenant_template_response.py">PutTenantTemplateResponse</a></code>

### Versions

Methods:

- <code title="get /tenants/{tenant_id}/templates/{template_id}/versions/{version}">client.tenants.templates.versions.<a href="./src/courier/resources/tenants/templates/versions.py">retrieve</a>(version, \*, tenant_id, template_id) -> <a href="./src/courier/types/base_template_tenant_association.py">BaseTemplateTenantAssociation</a></code>

# Translations

Types:

```python
from courier.types import TranslationRetrieveResponse
```

Methods:

- <code title="get /translations/{domain}/{locale}">client.translations.<a href="./src/courier/resources/translations.py">retrieve</a>(locale, \*, domain) -> str</code>
- <code title="put /translations/{domain}/{locale}">client.translations.<a href="./src/courier/resources/translations.py">update</a>(locale, \*, domain, \*\*<a href="src/courier/types/translation_update_params.py">params</a>) -> None</code>

# Users

## Preferences

Types:

```python
from courier.types.users import (
    BulkPreferenceTopic,
    TopicPreference,
    PreferenceRetrieveResponse,
    PreferenceBulkReplaceResponse,
    PreferenceBulkUpdateResponse,
    PreferenceRetrieveTopicResponse,
    PreferenceUpdateOrCreateTopicResponse,
)
```

Methods:

- <code title="get /users/{user_id}/preferences">client.users.preferences.<a href="./src/courier/resources/users/preferences.py">retrieve</a>(user_id, \*\*<a href="src/courier/types/users/preference_retrieve_params.py">params</a>) -> <a href="./src/courier/types/users/preference_retrieve_response.py">PreferenceRetrieveResponse</a></code>
- <code title="put /users/{user_id}/preferences">client.users.preferences.<a href="./src/courier/resources/users/preferences.py">bulk_replace</a>(user_id, \*\*<a href="src/courier/types/users/preference_bulk_replace_params.py">params</a>) -> <a href="./src/courier/types/users/preference_bulk_replace_response.py">PreferenceBulkReplaceResponse</a></code>
- <code title="post /users/{user_id}/preferences">client.users.preferences.<a href="./src/courier/resources/users/preferences.py">bulk_update</a>(user_id, \*\*<a href="src/courier/types/users/preference_bulk_update_params.py">params</a>) -> <a href="./src/courier/types/users/preference_bulk_update_response.py">PreferenceBulkUpdateResponse</a></code>
- <code title="delete /users/{user_id}/preferences/{topic_id}">client.users.preferences.<a href="./src/courier/resources/users/preferences.py">delete_topic</a>(topic_id, \*, user_id, \*\*<a href="src/courier/types/users/preference_delete_topic_params.py">params</a>) -> None</code>
- <code title="get /users/{user_id}/preferences/{topic_id}">client.users.preferences.<a href="./src/courier/resources/users/preferences.py">retrieve_topic</a>(topic_id, \*, user_id, \*\*<a href="src/courier/types/users/preference_retrieve_topic_params.py">params</a>) -> <a href="./src/courier/types/users/preference_retrieve_topic_response.py">PreferenceRetrieveTopicResponse</a></code>
- <code title="put /users/{user_id}/preferences/{topic_id}">client.users.preferences.<a href="./src/courier/resources/users/preferences.py">update_or_create_topic</a>(topic_id, \*, user_id, \*\*<a href="src/courier/types/users/preference_update_or_create_topic_params.py">params</a>) -> <a href="./src/courier/types/users/preference_update_or_create_topic_response.py">PreferenceUpdateOrCreateTopicResponse</a></code>

## Tenants

Types:

```python
from courier.types.users import TenantListResponse
```

Methods:

- <code title="get /users/{user_id}/tenants">client.users.tenants.<a href="./src/courier/resources/users/tenants.py">list</a>(user_id, \*\*<a href="src/courier/types/users/tenant_list_params.py">params</a>) -> <a href="./src/courier/types/users/tenant_list_response.py">TenantListResponse</a></code>
- <code title="put /users/{user_id}/tenants">client.users.tenants.<a href="./src/courier/resources/users/tenants.py">add_multiple</a>(user_id, \*\*<a href="src/courier/types/users/tenant_add_multiple_params.py">params</a>) -> None</code>
- <code title="put /users/{user_id}/tenants/{tenant_id}">client.users.tenants.<a href="./src/courier/resources/users/tenants.py">add_single</a>(tenant_id, \*, user_id, \*\*<a href="src/courier/types/users/tenant_add_single_params.py">params</a>) -> None</code>
- <code title="delete /users/{user_id}/tenants">client.users.tenants.<a href="./src/courier/resources/users/tenants.py">remove_all</a>(user_id) -> None</code>
- <code title="delete /users/{user_id}/tenants/{tenant_id}">client.users.tenants.<a href="./src/courier/resources/users/tenants.py">remove_single</a>(tenant_id, \*, user_id) -> None</code>

## Tokens

Types:

```python
from courier.types.users import UserToken, TokenRetrieveResponse, TokenListResponse
```

Methods:

- <code title="get /users/{user_id}/tokens/{token}">client.users.tokens.<a href="./src/courier/resources/users/tokens.py">retrieve</a>(token, \*, user_id) -> <a href="./src/courier/types/users/token_retrieve_response.py">TokenRetrieveResponse</a></code>
- <code title="patch /users/{user_id}/tokens/{token}">client.users.tokens.<a href="./src/courier/resources/users/tokens.py">update</a>(token, \*, user_id, \*\*<a href="src/courier/types/users/token_update_params.py">params</a>) -> None</code>
- <code title="get /users/{user_id}/tokens">client.users.tokens.<a href="./src/courier/resources/users/tokens.py">list</a>(user_id) -> <a href="./src/courier/types/users/token_list_response.py">TokenListResponse</a></code>
- <code title="delete /users/{user_id}/tokens/{token}">client.users.tokens.<a href="./src/courier/resources/users/tokens.py">delete</a>(token, \*, user_id) -> None</code>
- <code title="put /users/{user_id}/tokens">client.users.tokens.<a href="./src/courier/resources/users/tokens.py">add_multiple</a>(user_id, \*\*<a href="src/courier/types/users/token_add_multiple_params.py">params</a>) -> None</code>
- <code title="put /users/{user_id}/tokens/{token}">client.users.tokens.<a href="./src/courier/resources/users/tokens.py">add_single</a>(token, \*, user_id, \*\*<a href="src/courier/types/users/token_add_single_params.py">params</a>) -> None</code>
