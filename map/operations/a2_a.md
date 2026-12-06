<!-- Generated file — do not edit; regenerated with the SDK. -->

# A2A — operations

Accessor: `client.a2_a` · Source: `algovoi_co_uk/apis/a2_a.py` · 16 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.a2_a.scoped_auth_receipts_profile_ext_scoped_authorization_receipts_v1_head

- **Route**: `GET /ext/scoped-authorization-receipts/v1`
- **Server**: `default`
- **Signature**: `def scoped_auth_receipts_profile_ext_scoped_authorization_receipts_v1_head(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.a2_a.a2a_a2a_post

- **Route**: `POST /a2a`
- **Server**: `default`
- **Signature**: `def a2a_a2a_post(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.a2_a.a2a_gibberlink_a2a_gibberlink_post

- **Route**: `POST /a2a/gibberlink`
- **Server**: `default`
- **Signature**: `def a2a_gibberlink_a2a_gibberlink_post(*, tenant_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `tenant_id` — query
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, A2AGibberlinkA2AGibberlinkPostErrorBody]`
- **Error**: `A2AGibberlinkA2AGibberlinkPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `A2AGibberlinkA2AGibberlinkPostErrorBody` | `algovoi_co_uk/errors/a2_a_gibberlink_a2_a_gibberlink_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.a2_a.a2a_hint_a2a_get

- **Route**: `GET /a2a`
- **Server**: `default`
- **Signature**: `def a2a_hint_a2a_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.a2_a.a2a_jsonrpc_a2a_jsonrpc_post

- **Route**: `POST /a2a/jsonrpc`
- **Server**: `default`
- **Signature**: `def a2a_jsonrpc_a2a_jsonrpc_post(*, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, A2AJsonrpcA2AJsonrpcPostErrorBody]`
- **Error**: `A2AJsonrpcA2AJsonrpcPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `A2AJsonrpcA2AJsonrpcPostErrorBody` | `algovoi_co_uk/errors/a2_a_jsonrpc_a2_a_jsonrpc_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.a2_a.cancel_task_tasks_task_id_cancel_post

- **Route**: `POST /tasks/{task_id}:cancel`
- **Server**: `default`
- **Signature**: `def cancel_task_tasks_task_id_cancel_post(task_id: str, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, CancelTaskTasksTaskIdCancelPostErrorBody]`
- **Error**: `CancelTaskTasksTaskIdCancelPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelTaskTasksTaskIdCancelPostErrorBody` | `algovoi_co_uk/errors/cancel_task_tasks_task_id_cancel_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.a2_a.delete_tasks_by_task_id_push_notification_configs_by_config_id

- **Route**: `DELETE /tasks/{task_id}/pushNotificationConfigs/{config_id}`
- **Server**: `default`
- **Signature**: `def delete_tasks_by_task_id_push_notification_configs_by_config_id(task_id: str, config_id: str, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`, `config_id`
- **Params**: `task_id` — path · `config_id` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, DeleteTasksByTaskIdPushNotificationConfigsByConfigIdErrorBody]`
- **Error**: `DeleteTasksByTaskIdPushNotificationConfigsByConfigIdErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTasksByTaskIdPushNotificationConfigsByConfigIdErrorBody` | `algovoi_co_uk/errors/delete_tasks_by_task_id_push_notification_configs_by_config_id_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.a2_a.extended_agent_card_extended_agent_card_get

- **Route**: `GET /extendedAgentCard`
- **Server**: `default`
- **Signature**: `def extended_agent_card_extended_agent_card_get(*, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, ExtendedAgentCardExtendedAgentCardGetErrorBody]`
- **Error**: `ExtendedAgentCardExtendedAgentCardGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExtendedAgentCardExtendedAgentCardGetErrorBody` | `algovoi_co_uk/errors/extended_agent_card_extended_agent_card_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.a2_a.get_tasks_by_task_id_push_notification_configs

- **Route**: `GET /tasks/{task_id}/pushNotificationConfigs`
- **Server**: `default`
- **Signature**: `def get_tasks_by_task_id_push_notification_configs(task_id: str, *, config_id: str | None = None, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path · `config_id` — query · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, GetTasksByTaskIdPushNotificationConfigsErrorBody]`
- **Error**: `GetTasksByTaskIdPushNotificationConfigsErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTasksByTaskIdPushNotificationConfigsErrorBody` | `algovoi_co_uk/errors/get_tasks_by_task_id_push_notification_configs_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.a2_a.get_task_tasks_task_id_get

- **Route**: `GET /tasks/{task_id}`
- **Server**: `default`
- **Signature**: `def get_task_tasks_task_id_get(task_id: str, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, GetTaskTasksTaskIdGetErrorBody]`
- **Error**: `GetTaskTasksTaskIdGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTaskTasksTaskIdGetErrorBody` | `algovoi_co_uk/errors/get_task_tasks_task_id_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.a2_a.head_ext_scoped_authorization_receipts_v1

- **Route**: `HEAD /ext/scoped-authorization-receipts/v1`
- **Server**: `default`
- **Signature**: `def head_ext_scoped_authorization_receipts_v1(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

### client.a2_a.list_tasks_tasks_get

- **Route**: `GET /tasks`
- **Server**: `default`
- **Signature**: `def list_tasks_tasks_get(*, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, ListTasksTasksGetErrorBody]`
- **Error**: `ListTasksTasksGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTasksTasksGetErrorBody` | `algovoi_co_uk/errors/list_tasks_tasks_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.a2_a.message_stream_message_stream_post

- **Route**: `POST /message:stream`
- **Server**: `default`
- **Signature**: `def message_stream_message_stream_post(*, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, MessageStreamMessageStreamPostErrorBody]`
- **Error**: `MessageStreamMessageStreamPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MessageStreamMessageStreamPostErrorBody` | `algovoi_co_uk/errors/message_stream_message_stream_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.a2_a.push_notification_config_tasks_task_id_push_notification_configs_config_id_get

- **Route**: `GET /tasks/{task_id}/pushNotificationConfigs/{config_id}`
- **Server**: `default`
- **Signature**: `def push_notification_config_tasks_task_id_push_notification_configs_config_id_get(task_id: str, config_id: str, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`, `config_id`
- **Params**: `task_id` — path · `config_id` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, PushNotificationConfigTasksTaskIdPushNotificationConfigsConfigIdGetErrorBody]`
- **Error**: `PushNotificationConfigTasksTaskIdPushNotificationConfigsConfigIdGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PushNotificationConfigTasksTaskIdPushNotificationConfigsConfigIdGetErrorBody` | `algovoi_co_uk/errors/push_notification_config_tasks_task_id_push_notification_configs_config_id_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.a2_a.push_notification_config_tasks_task_id_push_notification_configs_post

- **Route**: `POST /tasks/{task_id}/pushNotificationConfigs`
- **Server**: `default`
- **Signature**: `def push_notification_config_tasks_task_id_push_notification_configs_post(task_id: str, *, config_id: str | None = None, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path · `config_id` — query · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, PushNotificationConfigTasksTaskIdPushNotificationConfigsPostErrorBody]`
- **Error**: `PushNotificationConfigTasksTaskIdPushNotificationConfigsPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PushNotificationConfigTasksTaskIdPushNotificationConfigsPostErrorBody` | `algovoi_co_uk/errors/push_notification_config_tasks_task_id_push_notification_configs_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.a2_a.send_message_message_send_post

- **Route**: `POST /message:send`
- **Server**: `default`
- **Signature**: `def send_message_message_send_post(body: SendMessageRequest | SendMessageRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, SendMessageMessageSendPostErrorBody]`
- **Error**: `SendMessageMessageSendPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SendMessageRequest` | `algovoi_co_uk/models/send_message_request.py` |
| `SendMessageRequestDict` | `algovoi_co_uk/models/send_message_request.py` |
| `SendMessageMessageSendPostErrorBody` | `algovoi_co_uk/errors/send_message_message_send_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

