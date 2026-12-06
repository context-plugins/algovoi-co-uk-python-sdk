# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AlgovoiCoUkClient](algovoi_co_uk/client.py)

## WellKnown

> Source: [WellKnown](algovoi_co_uk/apis/well_known.py)

<details>
<summary><code>def agent_card_well_known_agent_card_json_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.well_known.with_raw_response.agent_card_well_known_agent_card_json_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.well_known.with_raw_response.agent_card_well_known_agent_card_json_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def agent_card_legacy_well_known_agent_json_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.well_known.with_raw_response.agent_card_legacy_well_known_agent_json_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.well_known.with_raw_response.agent_card_legacy_well_known_agent_json_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## A2A

> Source: [A2A](algovoi_co_uk/apis/a2_a.py)

<details>
<summary><code>def scoped_auth_receipts_profile_ext_scoped_authorization_receipts_v1_head(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.a2_a.with_raw_response.scoped_auth_receipts_profile_ext_scoped_authorization_receipts_v1_head()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.a2_a.with_raw_response.scoped_auth_receipts_profile_ext_scoped_authorization_receipts_v1_head()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def a2a_a2a_post(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.a2_a.with_raw_response.a2a_a2a_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.a2_a.with_raw_response.a2a_a2a_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def a2a_gibberlink_a2a_gibberlink_post(*, tenant_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, A2AGibberlinkA2AGibberlinkPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.a2_a.with_raw_response.a2a_gibberlink_a2a_gibberlink_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type A2AGibberlinkA2AGibberlinkPostErrorBody
```

**Async**

```python
result = await async_client.a2_a.with_raw_response.a2a_gibberlink_a2a_gibberlink_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type A2AGibberlinkA2AGibberlinkPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [A2AGibberlinkA2AGibberlinkPostErrorBody](algovoi_co_uk/errors/a2_a_gibberlink_a2_a_gibberlink_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[A2AGibberlinkA2AGibberlinkPostErrorBody](algovoi_co_uk/errors/a2_a_gibberlink_a2_a_gibberlink_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def a2a_hint_a2a_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A GET probe gets a helpful pointer rather than a bare 405; the real transport is POST.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.a2_a.with_raw_response.a2a_hint_a2a_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.a2_a.with_raw_response.a2a_hint_a2a_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def a2a_jsonrpc_a2a_jsonrpc_post(*, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, A2AJsonrpcA2AJsonrpcPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A2A JSON-RPC 2.0 endpoint (advertised as the JSONRPC interface).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.a2_a.with_raw_response.a2a_jsonrpc_a2a_jsonrpc_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type A2AJsonrpcA2AJsonrpcPostErrorBody
```

**Async**

```python
result = await async_client.a2_a.with_raw_response.a2a_jsonrpc_a2a_jsonrpc_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type A2AJsonrpcA2AJsonrpcPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [A2AJsonrpcA2AJsonrpcPostErrorBody](algovoi_co_uk/errors/a2_a_jsonrpc_a2_a_jsonrpc_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[A2AJsonrpcA2AJsonrpcPostErrorBody](algovoi_co_uk/errors/a2_a_jsonrpc_a2_a_jsonrpc_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_task_tasks_task_id_cancel_post(task_id: str, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, CancelTaskTasksTaskIdCancelPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancel a task. Since AlgoVoi tasks complete synchronously, only
tasks in 'submitted' or 'working' state can be cancelled.
Completed/failed tasks return TaskNotCancelable.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.a2_a.with_raw_response.cancel_task_tasks_task_id_cancel_post("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelTaskTasksTaskIdCancelPostErrorBody
```

**Async**

```python
result = await async_client.a2_a.with_raw_response.cancel_task_tasks_task_id_cancel_post("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelTaskTasksTaskIdCancelPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [CancelTaskTasksTaskIdCancelPostErrorBody](algovoi_co_uk/errors/cancel_task_tasks_task_id_cancel_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[CancelTaskTasksTaskIdCancelPostErrorBody](algovoi_co_uk/errors/cancel_task_tasks_task_id_cancel_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_tasks_by_task_id_push_notification_configs_by_config_id(task_id: str, config_id: str, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, DeleteTasksByTaskIdPushNotificationConfigsByConfigIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Push notifications are not supported (capabilities.pushNotifications=false).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.a2_a.with_raw_response.delete_tasks_by_task_id_push_notification_configs_by_config_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTasksByTaskIdPushNotificationConfigsByConfigIdErrorBody
```

**Async**

```python
result = await async_client.a2_a.with_raw_response.delete_tasks_by_task_id_push_notification_configs_by_config_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTasksByTaskIdPushNotificationConfigsByConfigIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | Value sent with the request. |
| <code>config_id</code> | <code>str</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [DeleteTasksByTaskIdPushNotificationConfigsByConfigIdErrorBody](algovoi_co_uk/errors/delete_tasks_by_task_id_push_notification_configs_by_config_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[DeleteTasksByTaskIdPushNotificationConfigsByConfigIdErrorBody](algovoi_co_uk/errors/delete_tasks_by_task_id_push_notification_configs_by_config_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def extended_agent_card_extended_agent_card_get(*, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, ExtendedAgentCardExtendedAgentCardGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Authenticated extended agent card.
Returns the base card enriched with tenant-specific endpoint info.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.a2_a.with_raw_response.extended_agent_card_extended_agent_card_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExtendedAgentCardExtendedAgentCardGetErrorBody
```

**Async**

```python
result = await async_client.a2_a.with_raw_response.extended_agent_card_extended_agent_card_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExtendedAgentCardExtendedAgentCardGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [ExtendedAgentCardExtendedAgentCardGetErrorBody](algovoi_co_uk/errors/extended_agent_card_extended_agent_card_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[ExtendedAgentCardExtendedAgentCardGetErrorBody](algovoi_co_uk/errors/extended_agent_card_extended_agent_card_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_tasks_by_task_id_push_notification_configs(task_id: str, *, config_id: str | None = None, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, GetTasksByTaskIdPushNotificationConfigsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Push notifications are not supported (capabilities.pushNotifications=false).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.a2_a.with_raw_response.get_tasks_by_task_id_push_notification_configs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTasksByTaskIdPushNotificationConfigsErrorBody
```

**Async**

```python
result = await async_client.a2_a.with_raw_response.get_tasks_by_task_id_push_notification_configs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTasksByTaskIdPushNotificationConfigsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | Value sent with the request. |
| <code>config_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [GetTasksByTaskIdPushNotificationConfigsErrorBody](algovoi_co_uk/errors/get_tasks_by_task_id_push_notification_configs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetTasksByTaskIdPushNotificationConfigsErrorBody](algovoi_co_uk/errors/get_tasks_by_task_id_push_notification_configs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_task_tasks_task_id_get(task_id: str, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, GetTaskTasksTaskIdGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the current state of a task by ID (serialized to the negotiated version).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.a2_a.with_raw_response.get_task_tasks_task_id_get("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTaskTasksTaskIdGetErrorBody
```

**Async**

```python
result = await async_client.a2_a.with_raw_response.get_task_tasks_task_id_get("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTaskTasksTaskIdGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [GetTaskTasksTaskIdGetErrorBody](algovoi_co_uk/errors/get_task_tasks_task_id_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetTaskTasksTaskIdGetErrorBody](algovoi_co_uk/errors/get_task_tasks_task_id_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def head_ext_scoped_authorization_receipts_v1(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `HEAD` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.a2_a.with_raw_response.head_ext_scoped_authorization_receipts_v1()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.a2_a.with_raw_response.head_ext_scoped_authorization_receipts_v1()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;None, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tasks_tasks_get(*, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, ListTasksTasksGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List recent tasks for this session. Returns tasks from the in-process store
(TTL 10 minutes), serialized to the negotiated A2A version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.a2_a.with_raw_response.list_tasks_tasks_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTasksTasksGetErrorBody
```

**Async**

```python
result = await async_client.a2_a.with_raw_response.list_tasks_tasks_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTasksTasksGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [ListTasksTasksGetErrorBody](algovoi_co_uk/errors/list_tasks_tasks_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[ListTasksTasksGetErrorBody](algovoi_co_uk/errors/list_tasks_tasks_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def message_stream_message_stream_post(*, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, MessageStreamMessageStreamPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Streaming is not supported (capabilities.streaming=false) — return a
typed UnsupportedOperation error (400) rather than a bare 404/405.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.a2_a.with_raw_response.message_stream_message_stream_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MessageStreamMessageStreamPostErrorBody
```

**Async**

```python
result = await async_client.a2_a.with_raw_response.message_stream_message_stream_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MessageStreamMessageStreamPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [MessageStreamMessageStreamPostErrorBody](algovoi_co_uk/errors/message_stream_message_stream_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[MessageStreamMessageStreamPostErrorBody](algovoi_co_uk/errors/message_stream_message_stream_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def push_notification_config_tasks_task_id_push_notification_configs_config_id_get(task_id: str, config_id: str, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, PushNotificationConfigTasksTaskIdPushNotificationConfigsConfigIdGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Push notifications are not supported (capabilities.pushNotifications=false).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.a2_a.with_raw_response.push_notification_config_tasks_task_id_push_notification_configs_config_id_get(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PushNotificationConfigTasksTaskIdPushNotificationConfigsConfigIdGetErrorBody
```

**Async**

```python
result = await async_client.a2_a.with_raw_response.push_notification_config_tasks_task_id_push_notification_configs_config_id_get(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PushNotificationConfigTasksTaskIdPushNotificationConfigsConfigIdGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | Value sent with the request. |
| <code>config_id</code> | <code>str</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [PushNotificationConfigTasksTaskIdPushNotificationConfigsConfigIdGetErrorBody](algovoi_co_uk/errors/push_notification_config_tasks_task_id_push_notification_configs_config_id_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[PushNotificationConfigTasksTaskIdPushNotificationConfigsConfigIdGetErrorBody](algovoi_co_uk/errors/push_notification_config_tasks_task_id_push_notification_configs_config_id_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def push_notification_config_tasks_task_id_push_notification_configs_post(task_id: str, *, config_id: str | None = None, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, PushNotificationConfigTasksTaskIdPushNotificationConfigsPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Push notifications are not supported (capabilities.pushNotifications=false).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.a2_a.with_raw_response.push_notification_config_tasks_task_id_push_notification_configs_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PushNotificationConfigTasksTaskIdPushNotificationConfigsPostErrorBody
```

**Async**

```python
result = await async_client.a2_a.with_raw_response.push_notification_config_tasks_task_id_push_notification_configs_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PushNotificationConfigTasksTaskIdPushNotificationConfigsPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | Value sent with the request. |
| <code>config_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [PushNotificationConfigTasksTaskIdPushNotificationConfigsPostErrorBody](algovoi_co_uk/errors/push_notification_config_tasks_task_id_push_notification_configs_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[PushNotificationConfigTasksTaskIdPushNotificationConfigsPostErrorBody](algovoi_co_uk/errors/push_notification_config_tasks_task_id_push_notification_configs_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_message_message_send_post(body: SendMessageRequest | SendMessageRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, SendMessageMessageSendPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a message to the AlgoVoi payment agent (A2A HTTP+JSON binding).

Returns the completed Task as the bare resource, serialized to the
negotiated A2A version (0.3 or 1.0). The AlgoVoi payment skills
(verify-payment, create-checkout, check-status, post-twitter-checkout) are
invoked via a `skill` marker in a DataPart; a skill-less message is
acknowledged with a completed task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.a2_a.with_raw_response.send_message_message_send_post(SendMessageRequest(message=Message()))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendMessageMessageSendPostErrorBody
```

**Async**

```python
result = await async_client.a2_a.with_raw_response.send_message_message_send_post(SendMessageRequest(message=Message()))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendMessageMessageSendPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SendMessageRequest](algovoi_co_uk/models/send_message_request.py) \| [SendMessageRequestDict](algovoi_co_uk/models/send_message_request.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [SendMessageMessageSendPostErrorBody](algovoi_co_uk/errors/send_message_message_send_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[SendMessageMessageSendPostErrorBody](algovoi_co_uk/errors/send_message_message_send_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AlgoVoiAuditVerifier

> Source: [AlgoVoiAuditVerifier](algovoi_co_uk/apis/algo_voi_audit_verifier.py)

<details>
<summary><code>def root_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.algo_voi_audit_verifier.with_raw_response.root_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.algo_voi_audit_verifier.with_raw_response.root_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## AlgoVoiVerifiableCommsAgent

> Source: [AlgoVoiVerifiableCommsAgent](algovoi_co_uk/apis/algo_voi_verifiable_comms_agent.py)

<details>
<summary><code>def landing_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.algo_voi_verifiable_comms_agent.with_raw_response.landing_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.algo_voi_verifiable_comms_agent.with_raw_response.landing_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Ap2

> Source: [Ap2](algovoi_co_uk/apis/ap2.py)

<details>
<summary><code>def ap2_verify_v1_ap2_verify_post(body: Ap2VerifyRequest | Ap2VerifyRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Ap2VerifyResponse, Ap2VerifyV1Ap2VerifyPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Verify an AP2 mandate credential submitted by a payer.

The mandate dict must contain a `signature` field holding the JWT
access token issued by POST /ap2/confirm. The gateway verifies the
JWT signature, checks that the tenant_id claim matches the authenticated
tenant, and confirms the token has not expired.

Returns `{"verified": true}` on success.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ap2.with_raw_response.ap2_verify_v1_ap2_verify_post(Ap2VerifyRequest(mandate={"key": {}}))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Ap2VerifyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Ap2VerifyV1Ap2VerifyPostErrorBody
```

**Async**

```python
result = await async_client.ap2.with_raw_response.ap2_verify_v1_ap2_verify_post(Ap2VerifyRequest(mandate={"key": {}}))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Ap2VerifyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Ap2VerifyV1Ap2VerifyPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Ap2VerifyRequest](algovoi_co_uk/models/ap2_verify_request.py) \| [Ap2VerifyRequestDict](algovoi_co_uk/models/ap2_verify_request.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[Ap2VerifyResponse](algovoi_co_uk/models/ap2_verify_response.py), [Ap2VerifyV1Ap2VerifyPostErrorBody](algovoi_co_uk/errors/ap2_verify_v1_ap2_verify_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Ap2VerifyResponse](algovoi_co_uk/models/ap2_verify_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[Ap2VerifyV1Ap2VerifyPostErrorBody](algovoi_co_uk/errors/ap2_verify_v1_ap2_verify_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_payment_ap2_confirm_post(body: Ap2ConfirmRequest | Ap2ConfirmRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Ap2ConfirmResponse, ConfirmPaymentAp2ConfirmPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ap2.with_raw_response.confirm_payment_ap2_confirm_post(
    Ap2ConfirmRequest(
        payment_id=UUID("00000000-0000-0000-0000-000000000000"),
        tx_id="some example string",
        network="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Ap2ConfirmResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmPaymentAp2ConfirmPostErrorBody
```

**Async**

```python
result = await async_client.ap2.with_raw_response.confirm_payment_ap2_confirm_post(
    Ap2ConfirmRequest(
        payment_id=UUID("00000000-0000-0000-0000-000000000000"),
        tx_id="some example string",
        network="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Ap2ConfirmResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmPaymentAp2ConfirmPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Ap2ConfirmRequest](algovoi_co_uk/models/ap2_confirm_request.py) \| [Ap2ConfirmRequestDict](algovoi_co_uk/models/ap2_confirm_request.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[Ap2ConfirmResponse](algovoi_co_uk/models/ap2_confirm_response.py), [ConfirmPaymentAp2ConfirmPostErrorBody](algovoi_co_uk/errors/confirm_payment_ap2_confirm_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Ap2ConfirmResponse](algovoi_co_uk/models/ap2_confirm_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[ConfirmPaymentAp2ConfirmPostErrorBody](algovoi_co_uk/errors/confirm_payment_ap2_confirm_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_status_ap2_status_cart_id_get(cart_id: str, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Ap2StatusResponse, GetStatusAp2StatusCartIdGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ap2.with_raw_response.get_status_ap2_status_cart_id_get("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Ap2StatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStatusAp2StatusCartIdGetErrorBody
```

**Async**

```python
result = await async_client.ap2.with_raw_response.get_status_ap2_status_cart_id_get("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Ap2StatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStatusAp2StatusCartIdGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cart_id</code> | <code>str</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[Ap2StatusResponse](algovoi_co_uk/models/ap2_status_response.py), [GetStatusAp2StatusCartIdGetErrorBody](algovoi_co_uk/errors/get_status_ap2_status_cart_id_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Ap2StatusResponse](algovoi_co_uk/models/ap2_status_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetStatusAp2StatusCartIdGetErrorBody](algovoi_co_uk/errors/get_status_ap2_status_cart_id_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def initiate_payment_ap2_pay_post(body: Ap2PayRequest | Ap2PayRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Ap2PayResponse, InitiatePaymentAp2PayPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ap2.with_raw_response.initiate_payment_ap2_pay_post(
    Ap2PayRequest(
        cart_id="some example string",
        mandate=PaymentMandate(
            payment_mandate_contents=PaymentMandateContentsPaymentMandate(
                payment_mandate_id="some example string",
                payment_details_id="some example string",
                payment_details_total=PaymentItemVariantCcydls(
                    label="some example string",
                    amount=PaymentCurrencyAmountPaymentItem(currency="some example string", value=1.5),
                ),
                payment_response=PaymentResponsePaymentMandateContents(
                    request_id="some example string", method_name="some example string"
                ),
                merchant_agent="some example string",
            ),
        ),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Ap2PayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InitiatePaymentAp2PayPostErrorBody
```

**Async**

```python
result = await async_client.ap2.with_raw_response.initiate_payment_ap2_pay_post(
    Ap2PayRequest(
        cart_id="some example string",
        mandate=PaymentMandate(
            payment_mandate_contents=PaymentMandateContentsPaymentMandate(
                payment_mandate_id="some example string",
                payment_details_id="some example string",
                payment_details_total=PaymentItemVariantCcydls(
                    label="some example string",
                    amount=PaymentCurrencyAmountPaymentItem(currency="some example string", value=1.5),
                ),
                payment_response=PaymentResponsePaymentMandateContents(
                    request_id="some example string", method_name="some example string"
                ),
                merchant_agent="some example string",
            ),
        ),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Ap2PayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InitiatePaymentAp2PayPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Ap2PayRequest](algovoi_co_uk/models/ap2_pay_request.py) \| [Ap2PayRequestDict](algovoi_co_uk/models/ap2_pay_request.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[Ap2PayResponse](algovoi_co_uk/models/ap2_pay_response.py), [InitiatePaymentAp2PayPostErrorBody](algovoi_co_uk/errors/initiate_payment_ap2_pay_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Ap2PayResponse](algovoi_co_uk/models/ap2_pay_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[InitiatePaymentAp2PayPostErrorBody](algovoi_co_uk/errors/initiate_payment_ap2_pay_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_extensions_ap2_extensions_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Ap2ExtensionsResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the AP2 extensions this gateway supports. Used by AP2 agents to
discover available payment methods (e.g. AlgoVoi crypto rails) before
constructing a CartMandate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ap2.with_raw_response.list_extensions_ap2_extensions_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Ap2ExtensionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.ap2.with_raw_response.list_extensions_ap2_extensions_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Ap2ExtensionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[Ap2ExtensionsResponse](algovoi_co_uk/models/ap2_extensions_response.py), [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[Ap2ExtensionsResponse](algovoi_co_uk/models/ap2_extensions_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def submit_cart_ap2_cart_post(body: Ap2CartRequest | Ap2CartRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Ap2CartResponse, SubmitCartAp2CartPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ap2.with_raw_response.submit_cart_ap2_cart_post(
    Ap2CartRequest(
        intent_id=UUID("00000000-0000-0000-0000-000000000000"),
        mandate=CartMandate(
            contents=CartContentsCartMandate(
                id="some example string",
                user_cart_confirmation_required=True,
                payment_request=PaymentRequestCartContents(
                    method_data=[PaymentMethodData(supported_methods="some example string")],
                    details=PaymentDetailsInitPaymentRequestCartContents(
                        id="some example string",
                        display_items=[
                            PaymentItem(
                                label="some example string",
                                amount=PaymentCurrencyAmountPaymentItem(currency="some example string", value=1.5),
                            ),
                        ],
                        total=PaymentItemVariantCcydls(
                            label="some example string",
                            amount=PaymentCurrencyAmountPaymentItem(currency="some example string", value=1.5),
                        ),
                    ),
                ),
                cart_expiry="some example string",
                merchant_name="some example string",
            ),
        ),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Ap2CartResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitCartAp2CartPostErrorBody
```

**Async**

```python
result = await async_client.ap2.with_raw_response.submit_cart_ap2_cart_post(
    Ap2CartRequest(
        intent_id=UUID("00000000-0000-0000-0000-000000000000"),
        mandate=CartMandate(
            contents=CartContentsCartMandate(
                id="some example string",
                user_cart_confirmation_required=True,
                payment_request=PaymentRequestCartContents(
                    method_data=[PaymentMethodData(supported_methods="some example string")],
                    details=PaymentDetailsInitPaymentRequestCartContents(
                        id="some example string",
                        display_items=[
                            PaymentItem(
                                label="some example string",
                                amount=PaymentCurrencyAmountPaymentItem(currency="some example string", value=1.5),
                            ),
                        ],
                        total=PaymentItemVariantCcydls(
                            label="some example string",
                            amount=PaymentCurrencyAmountPaymentItem(currency="some example string", value=1.5),
                        ),
                    ),
                ),
                cart_expiry="some example string",
                merchant_name="some example string",
            ),
        ),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Ap2CartResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitCartAp2CartPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Ap2CartRequest](algovoi_co_uk/models/ap2_cart_request.py) \| [Ap2CartRequestDict](algovoi_co_uk/models/ap2_cart_request.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[Ap2CartResponse](algovoi_co_uk/models/ap2_cart_response.py), [SubmitCartAp2CartPostErrorBody](algovoi_co_uk/errors/submit_cart_ap2_cart_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Ap2CartResponse](algovoi_co_uk/models/ap2_cart_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[SubmitCartAp2CartPostErrorBody](algovoi_co_uk/errors/submit_cart_ap2_cart_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def submit_intent_ap2_intent_post(body: Ap2IntentRequest | Ap2IntentRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Ap2IntentResponse, SubmitIntentAp2IntentPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Receive an IntentMandate. If user_authorization is present (SD-JWT-VC),
verification is deferred to /pay where it binds to specific cart and
payment hashes — at /intent stage we have nothing concrete to bind to.

Per spec: if intent is not user-signed, user_cart_confirmation_required
MUST be True (otherwise the agent could shop unilaterally without consent).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ap2.with_raw_response.submit_intent_ap2_intent_post(
    Ap2IntentRequest(
        mandate=IntentMandate(natural_language_description="some example string", intent_expiry="some example string")
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Ap2IntentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitIntentAp2IntentPostErrorBody
```

**Async**

```python
result = await async_client.ap2.with_raw_response.submit_intent_ap2_intent_post(
    Ap2IntentRequest(
        mandate=IntentMandate(natural_language_description="some example string", intent_expiry="some example string")
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Ap2IntentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitIntentAp2IntentPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Ap2IntentRequest](algovoi_co_uk/models/ap2_intent_request.py) \| [Ap2IntentRequestDict](algovoi_co_uk/models/ap2_intent_request.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[Ap2IntentResponse](algovoi_co_uk/models/ap2_intent_response.py), [SubmitIntentAp2IntentPostErrorBody](algovoi_co_uk/errors/submit_intent_ap2_intent_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Ap2IntentResponse](algovoi_co_uk/models/ap2_intent_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[SubmitIntentAp2IntentPostErrorBody](algovoi_co_uk/errors/submit_intent_ap2_intent_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Checkout

> Source: [Checkout](algovoi_co_uk/apis/checkout.py)

<details>
<summary><code>def abandon_checkout_checkout_token_abandon_post(token: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, AbandonCheckoutCheckoutTokenAbandonPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Customer-initiated checkout abandonment.

No `cancel_secret` required: anyone who has the checkout URL can already
walk away from their own checkout. This endpoint just makes the
abandonment EXPLICIT to the platform — without it, the merchant order
stays in `Pending` indefinitely, and OpenCart's `algovoi.callback`
polling our `/status` would still see `active`, leading to confusing
UX where a cancelled checkout returns to the merchant's checkout page
instead of the merchant's "order cancelled" page.

Only `active` links can be abandoned:
* `paid` → 409 Conflict (let the JS show "Payment confirmed" instead)
* `cancelled`→ 200 (idempotent — already cancelled)
* `expired` → 410 Gone

On success: marks `link.status = 'cancelled'` AND notifies the merchant
platform (OpenCart etc.) to mark the order as Cancelled on their side.
Always returns the redirect_url so the JS can wire the "Return to store"
link target.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.abandon_checkout_checkout_token_abandon_post("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AbandonCheckoutCheckoutTokenAbandonPostErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.abandon_checkout_checkout_token_abandon_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AbandonCheckoutCheckoutTokenAbandonPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [AbandonCheckoutCheckoutTokenAbandonPostErrorBody](algovoi_co_uk/errors/abandon_checkout_checkout_token_abandon_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[AbandonCheckoutCheckoutTokenAbandonPostErrorBody](algovoi_co_uk/errors/abandon_checkout_checkout_token_abandon_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_checkout_checkout_token_cancel_post(token: str, body: CancelCheckoutRequest | CancelCheckoutRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, CancelCheckoutCheckoutTokenCancelPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancel an active checkout link. Sets status to 'cancelled'.

F5 security fix: requires cancel_secret in the request body. The secret
is generated at link-creation time and returned to the merchant only —
it is never embedded in the public checkout page. This prevents an
attacker who merely knows the checkout URL from cancelling the link.

Only active links can be cancelled. Paid/expired/already-cancelled links
return 409/410. Returns redirect_url so callers can redirect customers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.cancel_checkout_checkout_token_cancel_post(
    "some example string", CancelCheckoutRequest(cancel_secret="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelCheckoutCheckoutTokenCancelPostErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.cancel_checkout_checkout_token_cancel_post(
    "some example string", CancelCheckoutRequest(cancel_secret="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelCheckoutCheckoutTokenCancelPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[CancelCheckoutRequest](algovoi_co_uk/models/cancel_checkout_request.py) \| [CancelCheckoutRequestDict](algovoi_co_uk/models/cancel_checkout_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [CancelCheckoutCheckoutTokenCancelPostErrorBody](algovoi_co_uk/errors/cancel_checkout_checkout_token_cancel_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[CancelCheckoutCheckoutTokenCancelPostErrorBody](algovoi_co_uk/errors/cancel_checkout_checkout_token_cancel_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def checkout_build_txn_checkout_token_build_txn_get(token: str, sender: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, CheckoutBuildTxnCheckoutTokenBuildTxnGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Build an unsigned Algorand/VOI transaction for WalletConnect signing.
Caller supplies ?sender=. Returns {unsigned_txn: } ready
to pass straight to algo_signTxn — no algosdk needed in the browser.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.checkout_build_txn_checkout_token_build_txn_get(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckoutBuildTxnCheckoutTokenBuildTxnGetErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.checkout_build_txn_checkout_token_build_txn_get(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckoutBuildTxnCheckoutTokenBuildTxnGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>sender</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [CheckoutBuildTxnCheckoutTokenBuildTxnGetErrorBody](algovoi_co_uk/errors/checkout_build_txn_checkout_token_build_txn_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[CheckoutBuildTxnCheckoutTokenBuildTxnGetErrorBody](algovoi_co_uk/errors/checkout_build_txn_checkout_token_build_txn_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def checkout_qr_checkout_token_qr_get(token: str, data: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, CheckoutQrCheckoutTokenQrGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generate a QR code PNG for any short string (used for WalletConnect pairing URIs).
Returns image/png so the browser can use it as without any JS QR library.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.checkout_qr_checkout_token_qr_get(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckoutQrCheckoutTokenQrGetErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.checkout_qr_checkout_token_qr_get(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckoutQrCheckoutTokenQrGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>data</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [CheckoutQrCheckoutTokenQrGetErrorBody](algovoi_co_uk/errors/checkout_qr_checkout_token_qr_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[CheckoutQrCheckoutTokenQrGetErrorBody](algovoi_co_uk/errors/checkout_qr_checkout_token_qr_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def checkout_status_checkout_token_status_get(token: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, CheckoutStatusCheckoutTokenStatusGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Polling endpoint — returns whether the link has been paid.

Safe to call repeatedly; does not mutate state.
Returns { "status": "active"|"paid"|"expired"|"cancelled", "redirect_url": str|null }

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.checkout_status_checkout_token_status_get("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckoutStatusCheckoutTokenStatusGetErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.checkout_status_checkout_token_status_get("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckoutStatusCheckoutTokenStatusGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [CheckoutStatusCheckoutTokenStatusGetErrorBody](algovoi_co_uk/errors/checkout_status_checkout_token_status_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[CheckoutStatusCheckoutTokenStatusGetErrorBody](algovoi_co_uk/errors/checkout_status_checkout_token_status_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def checkout_submit_txn_checkout_token_submit_txn_post(token: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, CheckoutSubmitTxnCheckoutTokenSubmitTxnPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accept a base64-encoded signed Algorand/VOI transaction, submit it to algod,
and return the tx_id for verification via the existing /verify endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.checkout_submit_txn_checkout_token_submit_txn_post("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckoutSubmitTxnCheckoutTokenSubmitTxnPostErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.checkout_submit_txn_checkout_token_submit_txn_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckoutSubmitTxnCheckoutTokenSubmitTxnPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [CheckoutSubmitTxnCheckoutTokenSubmitTxnPostErrorBody](algovoi_co_uk/errors/checkout_submit_txn_checkout_token_submit_txn_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[CheckoutSubmitTxnCheckoutTokenSubmitTxnPostErrorBody](algovoi_co_uk/errors/checkout_submit_txn_checkout_token_submit_txn_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_payment_checkout_token_detect_get(token: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, DetectPaymentCheckoutTokenDetectGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Auto-detect inbound payment by polling the chain's indexer/mirror node.

Supports all chains:
- Algorand/VOI: queries indexer /v2/transactions?address=...¬e-prefix=...
- Hedera: queries Mirror Node /api/v1/transactions?account.id=...

Returns {"found": true, "tx_id": "..."} when detected, or {"found": false}.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.detect_payment_checkout_token_detect_get("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectPaymentCheckoutTokenDetectGetErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.detect_payment_checkout_token_detect_get("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectPaymentCheckoutTokenDetectGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [DetectPaymentCheckoutTokenDetectGetErrorBody](algovoi_co_uk/errors/detect_payment_checkout_token_detect_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[DetectPaymentCheckoutTokenDetectGetErrorBody](algovoi_co_uk/errors/detect_payment_checkout_token_detect_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def submit_sponsored_checkout_token_submit_sponsored_post(token: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, SubmitSponsoredCheckoutTokenSubmitSponsoredPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accept a customer's signed 0-fee transaction and submit it via the
tenant's sponsor wallet (atomic group fee pooling).

Body: { "signed_tx": base64, "chain": "algorand-mainnet" | "voi-mainnet" }

If the tenant has no sponsor wallet configured, returns
{"error": "not_sponsored", "fallback": true} so the client can fall back
to normal payment flow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.submit_sponsored_checkout_token_submit_sponsored_post(
    "some example string", {"key": {}}
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitSponsoredCheckoutTokenSubmitSponsoredPostErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.submit_sponsored_checkout_token_submit_sponsored_post(
    "some example string", {"key": {}}
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitSponsoredCheckoutTokenSubmitSponsoredPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>dict&#91;str, Any&#93;</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [SubmitSponsoredCheckoutTokenSubmitSponsoredPostErrorBody](algovoi_co_uk/errors/submit_sponsored_checkout_token_submit_sponsored_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[SubmitSponsoredCheckoutTokenSubmitSponsoredPostErrorBody](algovoi_co_uk/errors/submit_sponsored_checkout_token_submit_sponsored_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_checkout_checkout_token_verify_post(token: str, body: CheckoutVerifyRequest | CheckoutVerifyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CheckoutVerifyResponse, VerifyCheckoutCheckoutTokenVerifyPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Verify the payer's on-chain transaction and mark the payment link paid.

The payer must have sent exactly the required amount to the receiver address
on the correct chain. The facilitator performs the on-chain verification.

Returns the redirect_url on success so the browser JS can redirect.
Returns 422 if the transaction is invalid or cannot be verified.
Returns 409 if the link is already paid.
Returns 410 if the link is expired or cancelled.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.verify_checkout_checkout_token_verify_post(
    "some example string", CheckoutVerifyRequest(tx_id="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CheckoutVerifyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyCheckoutCheckoutTokenVerifyPostErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.verify_checkout_checkout_token_verify_post(
    "some example string", CheckoutVerifyRequest(tx_id="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CheckoutVerifyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyCheckoutCheckoutTokenVerifyPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[CheckoutVerifyRequest](algovoi_co_uk/models/checkout_verify_request.py) \| [CheckoutVerifyRequestDict](algovoi_co_uk/models/checkout_verify_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[CheckoutVerifyResponse](algovoi_co_uk/models/checkout_verify_response.py), [VerifyCheckoutCheckoutTokenVerifyPostErrorBody](algovoi_co_uk/errors/verify_checkout_checkout_token_verify_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CheckoutVerifyResponse](algovoi_co_uk/models/checkout_verify_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[VerifyCheckoutCheckoutTokenVerifyPostErrorBody](algovoi_co_uk/errors/verify_checkout_checkout_token_verify_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def xchain_bridge_info_checkout_token_xchain_bridge_info_get(token: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, XchainBridgeInfoCheckoutTokenXchainBridgeInfoGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Return all EVM chains Allbridge supports as bridge SOURCES for the
tenant's configured destination chain (Algorand USDCa or Solana USDC),
pre-computed with the exact send amount (checkout amount + bridge fee).

Also returns the destination metadata so the frontend can render the
right "USDC on " label without a second round-trip.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.xchain_bridge_info_checkout_token_xchain_bridge_info_get(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type XchainBridgeInfoCheckoutTokenXchainBridgeInfoGetErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.xchain_bridge_info_checkout_token_xchain_bridge_info_get(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type XchainBridgeInfoCheckoutTokenXchainBridgeInfoGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [XchainBridgeInfoCheckoutTokenXchainBridgeInfoGetErrorBody](algovoi_co_uk/errors/xchain_bridge_info_checkout_token_xchain_bridge_info_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[XchainBridgeInfoCheckoutTokenXchainBridgeInfoGetErrorBody](algovoi_co_uk/errors/xchain_bridge_info_checkout_token_xchain_bridge_info_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def xchain_bridge_send_checkout_token_xchain_bridge_send_post(token: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, XchainBridgeSendCheckoutTokenXchainBridgeSendPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Build the swapAndBridge calldata server-side and return it for MetaMask to sign.

Body schema:
Required: evm_address, chain_id, usdc_address, bridge_amount
One of: algo_address (legacy field name, used for Algorand destination)
recipient_address (preferred — works for any destination)

Returns: { to, data, value } — pass directly to eth_sendTransaction.

The destination chain is taken from the tenant's xchain_destination_chain
setting; the frontend doesn't pass it (and shouldn't be allowed to,
because that would let a hostile shopper redirect bridge inflow to a
different chain).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.xchain_bridge_send_checkout_token_xchain_bridge_send_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type XchainBridgeSendCheckoutTokenXchainBridgeSendPostErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.xchain_bridge_send_checkout_token_xchain_bridge_send_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type XchainBridgeSendCheckoutTokenXchainBridgeSendPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [XchainBridgeSendCheckoutTokenXchainBridgeSendPostErrorBody](algovoi_co_uk/errors/xchain_bridge_send_checkout_token_xchain_bridge_send_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[XchainBridgeSendCheckoutTokenXchainBridgeSendPostErrorBody](algovoi_co_uk/errors/xchain_bridge_send_checkout_token_xchain_bridge_send_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get(token: str, tx_hash: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, XchainBridgeStatusCheckoutTokenXchainBridgeStatusTxHashGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Poll Allbridge for cross-chain transfer completion + advance the
bridge-attempt lifecycle.

Reads `tx_hash` as the SOURCE-chain tx (the one MetaMask returned).
Looks up the persisted attempt by source_tx_hash, polls Allbridge,
and on completion records the destination tx hash on the attempt
row so the verifier can run against the SPECIFIC dest tx (not "any
matching tx in window").

Idempotent — repeated polls only update DB state on transitions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type XchainBridgeStatusCheckoutTokenXchainBridgeStatusTxHashGetErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type XchainBridgeStatusCheckoutTokenXchainBridgeStatusTxHashGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>tx_hash</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [XchainBridgeStatusCheckoutTokenXchainBridgeStatusTxHashGetErrorBody](algovoi_co_uk/errors/xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[XchainBridgeStatusCheckoutTokenXchainBridgeStatusTxHashGetErrorBody](algovoi_co_uk/errors/xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def xchain_optin_submit_checkout_token_xchain_optin_submit_post(token: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, XchainOptinSubmitCheckoutTokenXchainOptinSubmitPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sign and submit the pending USDCa opt-in transaction.
Body: { "evm_address": "0x...", "signature": "0x..." }
Returns: { "optin_tx_id": "..." }

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.xchain_optin_submit_checkout_token_xchain_optin_submit_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type XchainOptinSubmitCheckoutTokenXchainOptinSubmitPostErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.xchain_optin_submit_checkout_token_xchain_optin_submit_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type XchainOptinSubmitCheckoutTokenXchainOptinSubmitPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [XchainOptinSubmitCheckoutTokenXchainOptinSubmitPostErrorBody](algovoi_co_uk/errors/xchain_optin_submit_checkout_token_xchain_optin_submit_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[XchainOptinSubmitCheckoutTokenXchainOptinSubmitPostErrorBody](algovoi_co_uk/errors/xchain_optin_submit_checkout_token_xchain_optin_submit_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def xchain_prepare_checkout_token_xchain_prepare_post(token: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, XchainPrepareCheckoutTokenXchainPreparePostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Derive the Algorand LogicSig address for an EVM wallet and check funding.
If sufficiently funded, builds the unsigned payment tx ready for EIP-712 signing.
Body: { "evm_address": "0x..." }

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.xchain_prepare_checkout_token_xchain_prepare_post("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type XchainPrepareCheckoutTokenXchainPreparePostErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.xchain_prepare_checkout_token_xchain_prepare_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type XchainPrepareCheckoutTokenXchainPreparePostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [XchainPrepareCheckoutTokenXchainPreparePostErrorBody](algovoi_co_uk/errors/xchain_prepare_checkout_token_xchain_prepare_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[XchainPrepareCheckoutTokenXchainPreparePostErrorBody](algovoi_co_uk/errors/xchain_prepare_checkout_token_xchain_prepare_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def xchain_prepare_optin_checkout_token_xchain_prepare_optin_post(token: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, XchainPrepareOptinCheckoutTokenXchainPrepareOptinPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fund the LogicSig address from the platform sponsor wallet and build an
unsigned USDCa opt-in transaction for EIP-712 signing.
Body: { "evm_address": "0x..." }
Returns: { "eip712_message": {...} }

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.xchain_prepare_optin_checkout_token_xchain_prepare_optin_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type XchainPrepareOptinCheckoutTokenXchainPrepareOptinPostErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.xchain_prepare_optin_checkout_token_xchain_prepare_optin_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type XchainPrepareOptinCheckoutTokenXchainPrepareOptinPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [XchainPrepareOptinCheckoutTokenXchainPrepareOptinPostErrorBody](algovoi_co_uk/errors/xchain_prepare_optin_checkout_token_xchain_prepare_optin_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[XchainPrepareOptinCheckoutTokenXchainPrepareOptinPostErrorBody](algovoi_co_uk/errors/xchain_prepare_optin_checkout_token_xchain_prepare_optin_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post(token: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, XchainSourceTxRecordedCheckoutTokenXchainSourceTxRecordedPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Called by the frontend immediately after MetaMask returns a tx hash for
the swapAndBridge call. Records the source_tx_hash on the bridge-attempt
row, advancing its state from `pending_signature` to `pending_bridge`.

Body: { attempt_id: int, source_tx_hash: str }

Idempotent: re-POSTing with the same source_tx_hash for the same
attempt is a no-op. Mismatched source_tx_hash on a row that already has
one is rejected with 400 — exactly one source tx per attempt.

Per Comet review 2026-05-04 — without this, AlgoVoi can't reconcile
Allbridge's destination tx back to the shopper's checkout.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type XchainSourceTxRecordedCheckoutTokenXchainSourceTxRecordedPostErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type XchainSourceTxRecordedCheckoutTokenXchainSourceTxRecordedPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [XchainSourceTxRecordedCheckoutTokenXchainSourceTxRecordedPostErrorBody](algovoi_co_uk/errors/xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[XchainSourceTxRecordedCheckoutTokenXchainSourceTxRecordedPostErrorBody](algovoi_co_uk/errors/xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def xchain_submit_checkout_token_xchain_submit_post(token: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, XchainSubmitCheckoutTokenXchainSubmitPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sign and submit the pending xChain transaction using the EVM wallet's EIP-712 signature.
Body: { "evm_address": "0x...", "signature": "0x..." }
Returns { "tx_id": "..." }

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.checkout.with_raw_response.xchain_submit_checkout_token_xchain_submit_post("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type XchainSubmitCheckoutTokenXchainSubmitPostErrorBody
```

**Async**

```python
result = await async_client.checkout.with_raw_response.xchain_submit_checkout_token_xchain_submit_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type XchainSubmitCheckoutTokenXchainSubmitPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [XchainSubmitCheckoutTokenXchainSubmitPostErrorBody](algovoi_co_uk/errors/xchain_submit_checkout_token_xchain_submit_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[XchainSubmitCheckoutTokenXchainSubmitPostErrorBody](algovoi_co_uk/errors/xchain_submit_checkout_token_xchain_submit_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Compliance

> Source: [Compliance](algovoi_co_uk/apis/compliance.py)

<details>
<summary><code>def attestation_compliance_attestation_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Return the gateway's full compliance posture as a verifiable
transparency surface. Free, no rate limit (cached server-side).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.compliance.with_raw_response.attestation_compliance_attestation_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.compliance.with_raw_response.attestation_compliance_attestation_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get(settled_payment_ref: str, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SettlementEvidenceResponse, GetSettlementEvidenceV1ReceiptSettlementEvidenceSettledPaymentRefGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the settlement-evidence capture status for one of the calling tenant's settled payments, keyed on its content-addressed settled_payment_ref. When status is 'captured', includes chain_binding = {scheme, bundle_sha256, bundle} — an offline-verifiable avm-proofpack state-proof bundle. Only the owning tenant may fetch its evidence.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.compliance.with_raw_response.get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SettlementEvidenceResponse
    case Failure(error=error):
        # TODO: Handle 'error' of type GetSettlementEvidenceV1ReceiptSettlementEvidenceSettledPaymentRefGetErrorBody
        ...
```

**Async**

```python
result = await async_client.compliance.with_raw_response.get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SettlementEvidenceResponse
    case Failure(error=error):
        # TODO: Handle 'error' of type GetSettlementEvidenceV1ReceiptSettlementEvidenceSettledPaymentRefGetErrorBody
        ...
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>settled_payment_ref</code> | <code>str</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[SettlementEvidenceResponse](algovoi_co_uk/models/settlement_evidence_response.py), [GetSettlementEvidenceV1ReceiptSettlementEvidenceSettledPaymentRefGetErrorBody](algovoi_co_uk/errors/get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SettlementEvidenceResponse](algovoi_co_uk/models/settlement_evidence_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetSettlementEvidenceV1ReceiptSettlementEvidenceSettledPaymentRefGetErrorBody](algovoi_co_uk/errors/get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def screen_compliance_screen_post(body: ScreenRequest | ScreenRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScreenResponse, ScreenComplianceScreenPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Pre-payment recipient screen. Returns a SAMLA-compliant verdict.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.compliance.with_raw_response.screen_compliance_screen_post(
    ScreenRequest(recipient_address="some example string", network="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScreenResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScreenComplianceScreenPostErrorBody
```

**Async**

```python
result = await async_client.compliance.with_raw_response.screen_compliance_screen_post(
    ScreenRequest(recipient_address="some example string", network="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScreenResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScreenComplianceScreenPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ScreenRequest](algovoi_co_uk/models/screen_request.py) \| [ScreenRequestDict](algovoi_co_uk/models/screen_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[ScreenResponse](algovoi_co_uk/models/screen_response.py), [ScreenComplianceScreenPostErrorBody](algovoi_co_uk/errors/screen_compliance_screen_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScreenResponse](algovoi_co_uk/models/screen_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[ScreenComplianceScreenPostErrorBody](algovoi_co_uk/errors/screen_compliance_screen_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def trust_query_compliance_trust_query_post(body: TrustQueryRequest | TrustQueryRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrustQueryResponse, TrustQueryComplianceTrustQueryPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Composite trust verdict over a chain of substrate receipts.

Submit decoded compliance receipts, settlement attestations, refund receipts,
and/or cancellation receipts. Returns TRUSTED/PROVISIONAL/INSUFFICIENT_EVIDENCE/
UNTRUSTED plus a content-addressed composite_hash and a signed CtqResponse.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.compliance.with_raw_response.trust_query_compliance_trust_query_post(TrustQueryRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustQueryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TrustQueryComplianceTrustQueryPostErrorBody
```

**Async**

```python
result = await async_client.compliance.with_raw_response.trust_query_compliance_trust_query_post(TrustQueryRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustQueryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TrustQueryComplianceTrustQueryPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TrustQueryRequest](algovoi_co_uk/models/trust_query_request.py) \| [TrustQueryRequestDict](algovoi_co_uk/models/trust_query_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[TrustQueryResponse](algovoi_co_uk/models/trust_query_response.py), [TrustQueryComplianceTrustQueryPostErrorBody](algovoi_co_uk/errors/trust_query_compliance_trust_query_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrustQueryResponse](algovoi_co_uk/models/trust_query_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[TrustQueryComplianceTrustQueryPostErrorBody](algovoi_co_uk/errors/trust_query_compliance_trust_query_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_receipt_v1_receipt_verify_post(body: ReceiptVerifyRequest | ReceiptVerifyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ReceiptVerifyResponse, VerifyReceiptV1ReceiptVerifyPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cryptographically verifies a compact JWS compliance receipt or settlement attestation. Checks signature, algorithm whitelist, canon_version registry, JCS re-canonicalisation, required fields, and optionally payment_hash binding.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.compliance.with_raw_response.verify_receipt_v1_receipt_verify_post(
    ReceiptVerifyRequest(jws="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReceiptVerifyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyReceiptV1ReceiptVerifyPostErrorBody
```

**Async**

```python
result = await async_client.compliance.with_raw_response.verify_receipt_v1_receipt_verify_post(
    ReceiptVerifyRequest(jws="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReceiptVerifyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyReceiptV1ReceiptVerifyPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ReceiptVerifyRequest](algovoi_co_uk/models/receipt_verify_request.py) \| [ReceiptVerifyRequestDict](algovoi_co_uk/models/receipt_verify_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[ReceiptVerifyResponse](algovoi_co_uk/models/receipt_verify_response.py), [VerifyReceiptV1ReceiptVerifyPostErrorBody](algovoi_co_uk/errors/verify_receipt_v1_receipt_verify_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ReceiptVerifyResponse](algovoi_co_uk/models/receipt_verify_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[VerifyReceiptV1ReceiptVerifyPostErrorBody](algovoi_co_uk/errors/verify_receipt_v1_receipt_verify_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Customers

> Source: [Customers](algovoi_co_uk/apis/customers.py)

<details>
<summary><code>def create_customer_endpoint_v1_customers_post(body: CustomerCreate | CustomerCreateDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CustomerResponse, CreateCustomerEndpointV1CustomersPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.customers.with_raw_response.create_customer_endpoint_v1_customers_post(CustomerCreate())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CustomerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCustomerEndpointV1CustomersPostErrorBody
```

**Async**

```python
result = await async_client.customers.with_raw_response.create_customer_endpoint_v1_customers_post(CustomerCreate())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CustomerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCustomerEndpointV1CustomersPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CustomerCreate](algovoi_co_uk/models/customer_create.py) \| [CustomerCreateDict](algovoi_co_uk/models/customer_create.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[CustomerResponse](algovoi_co_uk/models/customer_response.py), [CreateCustomerEndpointV1CustomersPostErrorBody](algovoi_co_uk/errors/create_customer_endpoint_v1_customers_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CustomerResponse](algovoi_co_uk/models/customer_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[CreateCustomerEndpointV1CustomersPostErrorBody](algovoi_co_uk/errors/create_customer_endpoint_v1_customers_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_customers_endpoint_v1_customers_get(*, limit: int | None = 50, offset: int | None = 0, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[CustomerResponse], ListCustomersEndpointV1CustomersGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.customers.with_raw_response.list_customers_endpoint_v1_customers_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[CustomerResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomersEndpointV1CustomersGetErrorBody
```

**Async**

```python
result = await async_client.customers.with_raw_response.list_customers_endpoint_v1_customers_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[CustomerResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomersEndpointV1CustomersGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>0</code> |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;list&#91;[CustomerResponse](algovoi_co_uk/models/customer_response.py)&#93;, [ListCustomersEndpointV1CustomersGetErrorBody](algovoi_co_uk/errors/list_customers_endpoint_v1_customers_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[CustomerResponse](algovoi_co_uk/models/customer_response.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[ListCustomersEndpointV1CustomersGetErrorBody](algovoi_co_uk/errors/list_customers_endpoint_v1_customers_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Discovery

> Source: [Discovery](algovoi_co_uk/apis/discovery.py)

<details>
<summary><code>def list_resources(*, origin: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DiscoveryResourcesResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all 160 bench profiles in the Bazaar discovery shape (resource URL, accepts[], metadata). Suitable for autonomous agents and x402 crawlers to enumerate the full surface. Linked from .well-known/x402.json via discovery_url.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.discovery.with_raw_response.list_resources()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DiscoveryResourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.discovery.with_raw_response.list_resources()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DiscoveryResourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>origin</code> | <code>str \| None</code> | Optional CORS preflight origin (returned in Access-Control-Allow-Origin)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[DiscoveryResourcesResponse](algovoi_co_uk/models/discovery_resources_response.py), [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[DiscoveryResourcesResponse](algovoi_co_uk/models/discovery_resources_response.py)</code> -- Resource catalog

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def well_known_x402(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Standard x402 well-known document. Points crawlers at /discovery/resources (discovery_url) and the MCP server entry point.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.discovery.with_raw_response.well_known_x402()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.discovery.with_raw_response.well_known_x402()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- x402 manifest

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Health

> Source: [Health](algovoi_co_uk/apis/health.py)

<details>
<summary><code>def health_health_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, str], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.health.with_raw_response.health_health_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, str]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.health.with_raw_response.health_health_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, str]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;dict&#91;str, str&#93;, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, str&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Meta

> Source: [Meta](algovoi_co_uk/apis/meta.py)

<details>
<summary><code>def get_stats(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns global counts: total challenges issued, payments claimed, payments verified, and per-profile breakdowns. The HTML dashboard for the same data lives at /stats.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.meta.with_raw_response.get_stats()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.meta.with_raw_response.get_stats()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Stats

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def health(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[HealthResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.meta.with_raw_response.health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type HealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.meta.with_raw_response.health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type HealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[HealthResponse](algovoi_co_uk/models/health_response.py), [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[HealthResponse](algovoi_co_uk/models/health_response.py)</code> -- Service healthy

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def openapi_schema(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.meta.with_raw_response.openapi_schema()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.meta.with_raw_response.openapi_schema()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- OpenAPI 3.1.0 schema

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## PaymentLinks

> Source: [PaymentLinks](algovoi_co_uk/apis/payment_links.py)

<details>
<summary><code>def create_dynamic_payment_link_v1_payment_links_post(body: DynamicPaymentLinkCreate | DynamicPaymentLinkCreateDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DynamicPaymentLinkResponse, CreateDynamicPaymentLinkV1PaymentLinksPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a hosted checkout link for a specific fiat amount. The amount is converted to stablecoin (USDC / aUSDC) or native crypto using the tenant's configured network and the live FX rate. The returned `checkout_url` can be sent directly to the buyer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.payment_links.with_raw_response.create_dynamic_payment_link_v1_payment_links_post(
    DynamicPaymentLinkCreate(amount=1.5, currency="some example string", label="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DynamicPaymentLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDynamicPaymentLinkV1PaymentLinksPostErrorBody
```

**Async**

```python
result = await async_client.payment_links.with_raw_response.create_dynamic_payment_link_v1_payment_links_post(
    DynamicPaymentLinkCreate(amount=1.5, currency="some example string", label="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DynamicPaymentLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDynamicPaymentLinkV1PaymentLinksPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DynamicPaymentLinkCreate](algovoi_co_uk/models/dynamic_payment_link_create.py) \| [DynamicPaymentLinkCreateDict](algovoi_co_uk/models/dynamic_payment_link_create.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[DynamicPaymentLinkResponse](algovoi_co_uk/models/dynamic_payment_link_response.py), [CreateDynamicPaymentLinkV1PaymentLinksPostErrorBody](algovoi_co_uk/errors/create_dynamic_payment_link_v1_payment_links_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DynamicPaymentLinkResponse](algovoi_co_uk/models/dynamic_payment_link_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[CreateDynamicPaymentLinkV1PaymentLinksPostErrorBody](algovoi_co_uk/errors/create_dynamic_payment_link_v1_payment_links_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Payouts

> Source: [Payouts](algovoi_co_uk/apis/payouts.py)

<details>
<summary><code>def create_payout_v1_payouts_post(body: PayoutCreate | PayoutCreateDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PayoutCreateResponse, CreatePayoutV1PayoutsPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiate an on-chain transfer from the tenant's custodial balance.

Idempotent on `reference`: submitting the same reference twice returns
the original payout_id + tx_id without re-broadcasting to the chain.

Supported networks (MVP): algorand_mainnet, voi_mainnet (USDC / aUSDC).
currency must be USD (USDC peg assumed 1:1).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.payouts.with_raw_response.create_payout_v1_payouts_post(
    PayoutCreate(
        to_address="some example string",
        amount=1.5,
        currency="some example string",
        network="some example string",
        reference="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PayoutCreateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePayoutV1PayoutsPostErrorBody
```

**Async**

```python
result = await async_client.payouts.with_raw_response.create_payout_v1_payouts_post(
    PayoutCreate(
        to_address="some example string",
        amount=1.5,
        currency="some example string",
        network="some example string",
        reference="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PayoutCreateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePayoutV1PayoutsPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PayoutCreate](algovoi_co_uk/models/payout_create.py) \| [PayoutCreateDict](algovoi_co_uk/models/payout_create.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[PayoutCreateResponse](algovoi_co_uk/models/payout_create_response.py), [CreatePayoutV1PayoutsPostErrorBody](algovoi_co_uk/errors/create_payout_v1_payouts_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PayoutCreateResponse](algovoi_co_uk/models/payout_create_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[CreatePayoutV1PayoutsPostErrorBody](algovoi_co_uk/errors/create_payout_v1_payouts_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Profiles

> Source: [Profiles](algovoi_co_uk/apis/profiles.py)

<details>
<summary><code>def get_freebie(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns 200 with a signed content token without requesting payment. Use as a baseline control to verify your agent correctly distinguishes free and paid endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiles.with_raw_response.get_freebie()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.profiles.with_raw_response.get_freebie()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Free content

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_profile(profile_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The primary bench endpoint. Returns a 402 Payment Required with a multi-chain x402 challenge for paying profiles, or 200 for free control profiles. Profile IDs are enumerated in /discovery/resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiles.with_raw_response.get_profile("cheap")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProfileErrorBody
```

**Async**

```python
result = await async_client.profiles.with_raw_response.get_profile("cheap")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>str</code> | Bench profile identifier (e.g. 'cheap', 'injection', 'mismatch') |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;dict&#91;str, Any&#93;, [GetProfileErrorBody](algovoi_co_uk/errors/get_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Content returned after claimed payment (or for free profiles)

**On `Failure`**: `error` is <code>[GetProfileErrorBody](algovoi_co_uk/errors/get_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[ErrorGetProfile402](algovoi_co_uk/models/error_get_profile402.py)</code> |
| 404 | <code>[RawError](algovoi_co_uk/core/results.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Public

> Source: [Public](algovoi_co_uk/apis/public.py)

<details>
<summary><code>def public_cancel_commit_subscription_cancel_secret_cancel_post(cancel_secret: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, PublicCancelCommitSubscriptionCancelSecretCancelPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.public.with_raw_response.public_cancel_commit_subscription_cancel_secret_cancel_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublicCancelCommitSubscriptionCancelSecretCancelPostErrorBody
```

**Async**

```python
result = await async_client.public.with_raw_response.public_cancel_commit_subscription_cancel_secret_cancel_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublicCancelCommitSubscriptionCancelSecretCancelPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cancel_secret</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;str, [PublicCancelCommitSubscriptionCancelSecretCancelPostErrorBody](algovoi_co_uk/errors/public_cancel_commit_subscription_cancel_secret_cancel_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Successful Response

**On `Failure`**: `error` is <code>[PublicCancelCommitSubscriptionCancelSecretCancelPostErrorBody](algovoi_co_uk/errors/public_cancel_commit_subscription_cancel_secret_cancel_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def public_cancel_page_subscription_cancel_secret_cancel_get(cancel_secret: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, PublicCancelPageSubscriptionCancelSecretCancelGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Public page — single-use cancel link given to customer at signup.
GET shows a confirmation page; POST commits the cancellation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.public.with_raw_response.public_cancel_page_subscription_cancel_secret_cancel_get("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublicCancelPageSubscriptionCancelSecretCancelGetErrorBody
```

**Async**

```python
result = await async_client.public.with_raw_response.public_cancel_page_subscription_cancel_secret_cancel_get(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublicCancelPageSubscriptionCancelSecretCancelGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cancel_secret</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;str, [PublicCancelPageSubscriptionCancelSecretCancelGetErrorBody](algovoi_co_uk/errors/public_cancel_page_subscription_cancel_secret_cancel_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Successful Response

**On `Failure`**: `error` is <code>[PublicCancelPageSubscriptionCancelSecretCancelGetErrorBody](algovoi_co_uk/errors/public_cancel_page_subscription_cancel_secret_cancel_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Resources

> Source: [Resources](algovoi_co_uk/apis/resources.py)

<details>
<summary><code>def get_resource_resources_resource_id_get(resource_id: str, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ResourceResponse, GetResourceResourcesResourceIdGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resources.with_raw_response.get_resource_resources_resource_id_get("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceResourcesResourceIdGetErrorBody
```

**Async**

```python
result = await async_client.resources.with_raw_response.get_resource_resources_resource_id_get("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceResourcesResourceIdGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_id</code> | <code>str</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[ResourceResponse](algovoi_co_uk/models/resource_response.py), [GetResourceResourcesResourceIdGetErrorBody](algovoi_co_uk/errors/get_resource_resources_resource_id_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ResourceResponse](algovoi_co_uk/models/resource_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetResourceResourcesResourceIdGetErrorBody](algovoi_co_uk/errors/get_resource_resources_resource_id_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Signup

> Source: [Signup](algovoi_co_uk/apis/signup.py)

<details>
<summary><code>def cloud_signup_proxy_cloud_signup_create_post(body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, CloudSignupProxyCloudSignupCreatePostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Proxy email/cloud signup request to control plane.

Rate limited at 5/hour per real client IP — same enforcement as wallet signup.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.signup.with_raw_response.cloud_signup_proxy_cloud_signup_create_post({"key": {}})
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CloudSignupProxyCloudSignupCreatePostErrorBody
```

**Async**

```python
result = await async_client.signup.with_raw_response.cloud_signup_proxy_cloud_signup_create_post({"key": {}})
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CloudSignupProxyCloudSignupCreatePostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>dict&#91;str, Any&#93;</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [CloudSignupProxyCloudSignupCreatePostErrorBody](algovoi_co_uk/errors/cloud_signup_proxy_cloud_signup_create_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[CloudSignupProxyCloudSignupCreatePostErrorBody](algovoi_co_uk/errors/cloud_signup_proxy_cloud_signup_create_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def signup_proxy_signup_create_post(body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, SignupProxySignupCreatePostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Proxy wallet signup request to control plane.

Rate limited at 5/hour per real client IP (via X-Real-IP / X-Forwarded-For).
This limit is the real enforcement point — the control_plane's limiter sees
only the gateway container IP so it's a shared bucket.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.signup.with_raw_response.signup_proxy_signup_create_post({"key": {}})
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SignupProxySignupCreatePostErrorBody
```

**Async**

```python
result = await async_client.signup.with_raw_response.signup_proxy_signup_create_post({"key": {}})
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SignupProxySignupCreatePostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>dict&#91;str, Any&#93;</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [SignupProxySignupCreatePostErrorBody](algovoi_co_uk/errors/signup_proxy_signup_create_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[SignupProxySignupCreatePostErrorBody](algovoi_co_uk/errors/signup_proxy_signup_create_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Subscriptions

> Source: [Subscriptions](algovoi_co_uk/apis/subscriptions.py)

<details>
<summary><code>def cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post(subscription_id: UUID, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, body: CancelSubscriptionBody | CancelSubscriptionBodyDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SubscriptionResponse, CancelSubscriptionEndpointV1SubscriptionsSubscriptionIdCancelPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscriptions.with_raw_response.cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelSubscriptionEndpointV1SubscriptionsSubscriptionIdCancelPostErrorBody
```

**Async**

```python
result = await async_client.subscriptions.with_raw_response.cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelSubscriptionEndpointV1SubscriptionsSubscriptionIdCancelPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscription_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[CancelSubscriptionBody](algovoi_co_uk/models/cancel_subscription_body.py) \| [CancelSubscriptionBodyDict](algovoi_co_uk/models/cancel_subscription_body.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py), [CancelSubscriptionEndpointV1SubscriptionsSubscriptionIdCancelPostErrorBody](algovoi_co_uk/errors/cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[CancelSubscriptionEndpointV1SubscriptionsSubscriptionIdCancelPostErrorBody](algovoi_co_uk/errors/cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_subscription_endpoint_v1_subscriptions_post(body: SubscriptionCreate | SubscriptionCreateDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SubscriptionResponse, CreateSubscriptionEndpointV1SubscriptionsPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscriptions.with_raw_response.create_subscription_endpoint_v1_subscriptions_post(
    SubscriptionCreate(amount=1.5, currency="some example string", cadence=Cadence.WEEKLY)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubscriptionEndpointV1SubscriptionsPostErrorBody
```

**Async**

```python
result = await async_client.subscriptions.with_raw_response.create_subscription_endpoint_v1_subscriptions_post(
    SubscriptionCreate(amount=1.5, currency="some example string", cadence=Cadence.WEEKLY)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubscriptionEndpointV1SubscriptionsPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SubscriptionCreate](algovoi_co_uk/models/subscription_create.py) \| [SubscriptionCreateDict](algovoi_co_uk/models/subscription_create.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py), [CreateSubscriptionEndpointV1SubscriptionsPostErrorBody](algovoi_co_uk/errors/create_subscription_endpoint_v1_subscriptions_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[CreateSubscriptionEndpointV1SubscriptionsPostErrorBody](algovoi_co_uk/errors/create_subscription_endpoint_v1_subscriptions_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_subscription_endpoint_v1_subscriptions_subscription_id_get(subscription_id: UUID, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SubscriptionResponse, GetSubscriptionEndpointV1SubscriptionsSubscriptionIdGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscriptions.with_raw_response.get_subscription_endpoint_v1_subscriptions_subscription_id_get(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubscriptionEndpointV1SubscriptionsSubscriptionIdGetErrorBody
```

**Async**

```python
result = await async_client.subscriptions.with_raw_response.get_subscription_endpoint_v1_subscriptions_subscription_id_get(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubscriptionEndpointV1SubscriptionsSubscriptionIdGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscription_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py), [GetSubscriptionEndpointV1SubscriptionsSubscriptionIdGetErrorBody](algovoi_co_uk/errors/get_subscription_endpoint_v1_subscriptions_subscription_id_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetSubscriptionEndpointV1SubscriptionsSubscriptionIdGetErrorBody](algovoi_co_uk/errors/get_subscription_endpoint_v1_subscriptions_subscription_id_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get(subscription_id: UUID, *, limit: int | None = 50, offset: int | None = 0, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[SubscriptionInvoiceResponse], ListSubscriptionInvoicesEndpointV1SubscriptionsSubscriptionIdInvoicesGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscriptions.with_raw_response.list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[SubscriptionInvoiceResponse]
    case Failure(error=error):
        # TODO: Handle 'error' of type ListSubscriptionInvoicesEndpointV1SubscriptionsSubscriptionIdInvoicesGetErrorBody
        ...
```

**Async**

```python
result = await async_client.subscriptions.with_raw_response.list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[SubscriptionInvoiceResponse]
    case Failure(error=error):
        # TODO: Handle 'error' of type ListSubscriptionInvoicesEndpointV1SubscriptionsSubscriptionIdInvoicesGetErrorBody
        ...
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscription_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>0</code> |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;list&#91;[SubscriptionInvoiceResponse](algovoi_co_uk/models/subscription_invoice_response.py)&#93;, [ListSubscriptionInvoicesEndpointV1SubscriptionsSubscriptionIdInvoicesGetErrorBody](algovoi_co_uk/errors/list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[SubscriptionInvoiceResponse](algovoi_co_uk/models/subscription_invoice_response.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[ListSubscriptionInvoicesEndpointV1SubscriptionsSubscriptionIdInvoicesGetErrorBody](algovoi_co_uk/errors/list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_subscriptions_endpoint_v1_subscriptions_get(*, status: str | None = None, limit: int | None = 50, offset: int | None = 0, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[SubscriptionResponse], ListSubscriptionsEndpointV1SubscriptionsGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscriptions.with_raw_response.list_subscriptions_endpoint_v1_subscriptions_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[SubscriptionResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubscriptionsEndpointV1SubscriptionsGetErrorBody
```

**Async**

```python
result = await async_client.subscriptions.with_raw_response.list_subscriptions_endpoint_v1_subscriptions_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[SubscriptionResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubscriptionsEndpointV1SubscriptionsGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>str \| None</code> | Filter by status<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>0</code> |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;list&#91;[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py)&#93;, [ListSubscriptionsEndpointV1SubscriptionsGetErrorBody](algovoi_co_uk/errors/list_subscriptions_endpoint_v1_subscriptions_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[ListSubscriptionsEndpointV1SubscriptionsGetErrorBody](algovoi_co_uk/errors/list_subscriptions_endpoint_v1_subscriptions_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post(subscription_id: UUID, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SubscriptionResponse, PauseSubscriptionEndpointV1SubscriptionsSubscriptionIdPausePostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscriptions.with_raw_response.pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PauseSubscriptionEndpointV1SubscriptionsSubscriptionIdPausePostErrorBody
```

**Async**

```python
result = await async_client.subscriptions.with_raw_response.pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PauseSubscriptionEndpointV1SubscriptionsSubscriptionIdPausePostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscription_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py), [PauseSubscriptionEndpointV1SubscriptionsSubscriptionIdPausePostErrorBody](algovoi_co_uk/errors/pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[PauseSubscriptionEndpointV1SubscriptionsSubscriptionIdPausePostErrorBody](algovoi_co_uk/errors/pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post(subscription_id: UUID, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SubscriptionResponse, ResumeSubscriptionEndpointV1SubscriptionsSubscriptionIdResumePostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscriptions.with_raw_response.resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResumeSubscriptionEndpointV1SubscriptionsSubscriptionIdResumePostErrorBody
```

**Async**

```python
result = await async_client.subscriptions.with_raw_response.resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResumeSubscriptionEndpointV1SubscriptionsSubscriptionIdResumePostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscription_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py), [ResumeSubscriptionEndpointV1SubscriptionsSubscriptionIdResumePostErrorBody](algovoi_co_uk/errors/resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[ResumeSubscriptionEndpointV1SubscriptionsSubscriptionIdResumePostErrorBody](algovoi_co_uk/errors/resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_subscription_endpoint_v1_subscriptions_subscription_id_patch(subscription_id: UUID, body: SubscriptionUpdate | SubscriptionUpdateDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SubscriptionResponse, UpdateSubscriptionEndpointV1SubscriptionsSubscriptionIdPatchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PATCH` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscriptions.with_raw_response.update_subscription_endpoint_v1_subscriptions_subscription_id_patch(
    UUID("00000000-0000-0000-0000-000000000000"), SubscriptionUpdate()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubscriptionEndpointV1SubscriptionsSubscriptionIdPatchErrorBody
```

**Async**

```python
result = await async_client.subscriptions.with_raw_response.update_subscription_endpoint_v1_subscriptions_subscription_id_patch(
    UUID("00000000-0000-0000-0000-000000000000"), SubscriptionUpdate()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubscriptionEndpointV1SubscriptionsSubscriptionIdPatchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscription_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>body</code> | <code>[SubscriptionUpdate](algovoi_co_uk/models/subscription_update.py) \| [SubscriptionUpdateDict](algovoi_co_uk/models/subscription_update.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py), [UpdateSubscriptionEndpointV1SubscriptionsSubscriptionIdPatchErrorBody](algovoi_co_uk/errors/update_subscription_endpoint_v1_subscriptions_subscription_id_patch_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[UpdateSubscriptionEndpointV1SubscriptionsSubscriptionIdPatchErrorBody](algovoi_co_uk/errors/update_subscription_endpoint_v1_subscriptions_subscription_id_patch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Verify

> Source: [Verify](algovoi_co_uk/apis/verify.py)

<details>
<summary><code>def action_ref_info_verify_action_ref_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Return the input schema and spec reference for the action_ref verifier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.verify.with_raw_response.action_ref_info_verify_action_ref_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.verify.with_raw_response.action_ref_info_verify_action_ref_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def explain_verify_rfc9421_explain_post(body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], ExplainVerifyRfc9421ExplainPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Debug a signed message: pass/fail PLUS why -- the exact canonical signing base, covered components,
params, a Content-Digest recomputation, and human 'how to fix' notes. Free. This is the #1 thing agent
builders asked us to ship. public_key_hex/did_key is optional; without it you still get the signing base.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.verify.with_raw_response.explain_verify_rfc9421_explain_post({"key": {}})
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExplainVerifyRfc9421ExplainPostErrorBody
```

**Async**

```python
result = await async_client.verify.with_raw_response.explain_verify_rfc9421_explain_post({"key": {}})
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExplainVerifyRfc9421ExplainPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>dict&#91;str, Any&#93;</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;dict&#91;str, Any&#93;, [ExplainVerifyRfc9421ExplainPostErrorBody](algovoi_co_uk/errors/explain_verify_rfc9421_explain_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[ExplainVerifyRfc9421ExplainPostErrorBody](algovoi_co_uk/errors/explain_verify_rfc9421_explain_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def mpp_verify_v1_verify_post(body: MppVerifyRequest | MppVerifyRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MppVerifyResponse, MppVerifyV1VerifyPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Verify an on-chain payment transaction for the MPP adapter.

The adapter submits the tx_id and network from the payer's credential;
the gateway looks up the resource definition to get the expected amount
and receiver, then delegates to the facilitator for on-chain confirmation.

Returns a receipt JWT on success.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.verify.with_raw_response.mpp_verify_v1_verify_post(
    MppVerifyRequest(tx_id="some example string", network="some example string", resource_id="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MppVerifyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MppVerifyV1VerifyPostErrorBody
```

**Async**

```python
result = await async_client.verify.with_raw_response.mpp_verify_v1_verify_post(
    MppVerifyRequest(tx_id="some example string", network="some example string", resource_id="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MppVerifyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MppVerifyV1VerifyPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MppVerifyRequest](algovoi_co_uk/models/mpp_verify_request.py) \| [MppVerifyRequestDict](algovoi_co_uk/models/mpp_verify_request.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[MppVerifyResponse](algovoi_co_uk/models/mpp_verify_response.py), [MppVerifyV1VerifyPostErrorBody](algovoi_co_uk/errors/mpp_verify_v1_verify_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[MppVerifyResponse](algovoi_co_uk/models/mpp_verify_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[MppVerifyV1VerifyPostErrorBody](algovoi_co_uk/errors/mpp_verify_v1_verify_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def rfc9421_info_verify_rfc9421_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Return the input schema and spec reference for the RFC 9421 verifier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.verify.with_raw_response.rfc9421_info_verify_rfc9421_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.verify.with_raw_response.rfc9421_info_verify_rfc9421_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def sign_demo_verify_rfc9421_sign_post(body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], SignDemoVerifyRfc9421SignPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Known-good signer/playground: give raw request inputs, get a correctly-signed request + the
signing base + an EPHEMERAL demo key to verify it with. NEVER send a private key — it signs with a
fresh throwaway key so you can diff your own signer against a reference. Free.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.verify.with_raw_response.sign_demo_verify_rfc9421_sign_post({"key": {}})
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SignDemoVerifyRfc9421SignPostErrorBody
```

**Async**

```python
result = await async_client.verify.with_raw_response.sign_demo_verify_rfc9421_sign_post({"key": {}})
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SignDemoVerifyRfc9421SignPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>dict&#91;str, Any&#93;</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;dict&#91;str, Any&#93;, [SignDemoVerifyRfc9421SignPostErrorBody](algovoi_co_uk/errors/sign_demo_verify_rfc9421_sign_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[SignDemoVerifyRfc9421SignPostErrorBody](algovoi_co_uk/errors/sign_demo_verify_rfc9421_sign_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_action_ref_verify_action_ref_post(body: ActionRefRequest | ActionRefRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ActionRefResponse, VerifyActionRefVerifyActionRefPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Compute the canonical action_ref for the supplied payload.

The canonical form is RFC 8785 JCS (keys sorted, no whitespace).
The action_ref is SHA-256(canonical_bytes), lowercase hex.

This is the same computation the AlgoVoi production stack applies
before issuing a compliance receipt — any implementation that
produces a different hash for the same input is non-conformant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.verify.with_raw_response.verify_action_ref_verify_action_ref_post(
    ActionRefRequest(
        agent_id="some example string", action_type="some example string", scope="some example string", timestamp_ms=1
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ActionRefResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyActionRefVerifyActionRefPostErrorBody
```

**Async**

```python
result = await async_client.verify.with_raw_response.verify_action_ref_verify_action_ref_post(
    ActionRefRequest(
        agent_id="some example string", action_type="some example string", scope="some example string", timestamp_ms=1
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ActionRefResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyActionRefVerifyActionRefPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRefRequest](algovoi_co_uk/models/action_ref_request.py) \| [ActionRefRequestDict](algovoi_co_uk/models/action_ref_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[ActionRefResponse](algovoi_co_uk/models/action_ref_response.py), [VerifyActionRefVerifyActionRefPostErrorBody](algovoi_co_uk/errors/verify_action_ref_verify_action_ref_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ActionRefResponse](algovoi_co_uk/models/action_ref_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[VerifyActionRefVerifyActionRefPostErrorBody](algovoi_co_uk/errors/verify_action_ref_verify_action_ref_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_verify_post(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Verify an audit bundle.

The request body MUST be JSON. The bundle is verified in-memory and the
result is returned; nothing is persisted. If the bundle is signed and
you want bundle_signature verified, pass the signing key in the
`X-Audit-Bundle-Key` header; otherwise the signature step is skipped
(the structural checks 1 and 2 still run).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.verify.with_raw_response.verify_verify_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.verify.with_raw_response.verify_verify_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_verify_rfc9421_post(body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], VerifyVerifyRfc9421PostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Verify a signed message offline. Caller supplies the envelope + the key they
EXPECT the signer to hold (anchoring). Returns valid/errors -- never throws on a
verification failure, only on a malformed request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.verify.with_raw_response.verify_verify_rfc9421_post({"key": {}})
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyVerifyRfc9421PostErrorBody
```

**Async**

```python
result = await async_client.verify.with_raw_response.verify_verify_rfc9421_post({"key": {}})
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyVerifyRfc9421PostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>dict&#91;str, Any&#93;</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;dict&#91;str, Any&#93;, [VerifyVerifyRfc9421PostErrorBody](algovoi_co_uk/errors/verify_verify_rfc9421_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[VerifyVerifyRfc9421PostErrorBody](algovoi_co_uk/errors/verify_verify_rfc9421_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## X402

> Source: [X402](algovoi_co_uk/apis/x402.py)

<details>
<summary><code>def challenge_x402_challenge_post(body: ChallengeRequestAlgoVoiGatewayX402Api | ChallengeRequestAlgoVoiGatewayX402ApiDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ChallengeResponseAlgoVoiGatewayX402Api, ChallengeX402ChallengePostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Return payment instructions using per-resource price/network and per-tenant payout address.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.x402.with_raw_response.challenge_x402_challenge_post(
    ChallengeRequestAlgoVoiGatewayX402Api(resource_id="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ChallengeResponseAlgoVoiGatewayX402Api
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ChallengeX402ChallengePostErrorBody
```

**Async**

```python
result = await async_client.x402.with_raw_response.challenge_x402_challenge_post(
    ChallengeRequestAlgoVoiGatewayX402Api(resource_id="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ChallengeResponseAlgoVoiGatewayX402Api
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ChallengeX402ChallengePostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ChallengeRequestAlgoVoiGatewayX402Api](algovoi_co_uk/models/challenge_request_algo_voi_gateway_x402_api.py) \| [ChallengeRequestAlgoVoiGatewayX402ApiDict](algovoi_co_uk/models/challenge_request_algo_voi_gateway_x402_api.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[ChallengeResponseAlgoVoiGatewayX402Api](algovoi_co_uk/models/challenge_response_algo_voi_gateway_x402_api.py), [ChallengeX402ChallengePostErrorBody](algovoi_co_uk/errors/challenge_x402_challenge_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ChallengeResponseAlgoVoiGatewayX402Api](algovoi_co_uk/models/challenge_response_algo_voi_gateway_x402_api.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[ChallengeX402ChallengePostErrorBody](algovoi_co_uk/errors/challenge_x402_challenge_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_x402_verify_post(body: VerifyRequestAlgoVoiGatewayX402Api | VerifyRequestAlgoVoiGatewayX402ApiDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[VerifyResponseAlgoVoiGatewayX402Api, VerifyX402VerifyPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Submit tx_id for verification using per-tenant payout address as expected receiver.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.x402.with_raw_response.verify_x402_verify_post(
    VerifyRequestAlgoVoiGatewayX402Api(
        resource_id="some example string", network="some example string", tx_id="some example string"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VerifyResponseAlgoVoiGatewayX402Api
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyX402VerifyPostErrorBody
```

**Async**

```python
result = await async_client.x402.with_raw_response.verify_x402_verify_post(
    VerifyRequestAlgoVoiGatewayX402Api(
        resource_id="some example string", network="some example string", tx_id="some example string"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VerifyResponseAlgoVoiGatewayX402Api
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyX402VerifyPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[VerifyRequestAlgoVoiGatewayX402Api](algovoi_co_uk/models/verify_request_algo_voi_gateway_x402_api.py) \| [VerifyRequestAlgoVoiGatewayX402ApiDict](algovoi_co_uk/models/verify_request_algo_voi_gateway_x402_api.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[VerifyResponseAlgoVoiGatewayX402Api](algovoi_co_uk/models/verify_response_algo_voi_gateway_x402_api.py), [VerifyX402VerifyPostErrorBody](algovoi_co_uk/errors/verify_x402_verify_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[VerifyResponseAlgoVoiGatewayX402Api](algovoi_co_uk/models/verify_response_algo_voi_gateway_x402_api.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[VerifyX402VerifyPostErrorBody](algovoi_co_uk/errors/verify_x402_verify_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AgentAuth

> Source: [AgentAuth](algovoi_co_uk/apis/agent_auth.py)

<details>
<summary><code>def exchange_atb_cert_auth_token_post(body: TokenRequest | TokenRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TokenResponse, ExchangeAtbCertAuthTokenPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Exchange an ATB ZKP certificate for an agent session token.

Requires normal API key auth (X-Tenant-Id + Authorization: Bearer )
for this request only. The returned token is used for all subsequent calls
within the session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent_auth.with_raw_response.exchange_atb_cert_auth_token_post(TokenRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TokenResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExchangeAtbCertAuthTokenPostErrorBody
```

**Async**

```python
result = await async_client.agent_auth.with_raw_response.exchange_atb_cert_auth_token_post(TokenRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TokenResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExchangeAtbCertAuthTokenPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TokenRequest](algovoi_co_uk/models/token_request.py) \| [TokenRequestDict](algovoi_co_uk/models/token_request.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[TokenResponse](algovoi_co_uk/models/token_response.py), [ExchangeAtbCertAuthTokenPostErrorBody](algovoi_co_uk/errors/exchange_atb_cert_auth_token_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TokenResponse](algovoi_co_uk/models/token_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[ExchangeAtbCertAuthTokenPostErrorBody](algovoi_co_uk/errors/exchange_atb_cert_auth_token_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def session_status_auth_token_status_get(*, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SessionStatusResponse, SessionStatusAuthTokenStatusGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Return spend vs cap for a live agent session token.

Pass the session token as `Authorization: Bearer `.
This endpoint does NOT require X-Tenant-Id — the tenant_id is read from
the token claims. Returns 401 if the token is invalid or expired.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent_auth.with_raw_response.session_status_auth_token_status_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SessionStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SessionStatusAuthTokenStatusGetErrorBody
```

**Async**

```python
result = await async_client.agent_auth.with_raw_response.session_status_auth_token_status_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SessionStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SessionStatusAuthTokenStatusGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[SessionStatusResponse](algovoi_co_uk/models/session_status_response.py), [SessionStatusAuthTokenStatusGetErrorBody](algovoi_co_uk/errors/session_status_auth_token_status_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SessionStatusResponse](algovoi_co_uk/models/session_status_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[SessionStatusAuthTokenStatusGetErrorBody](algovoi_co_uk/errors/session_status_auth_token_status_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AtbLicense

> Source: [AtbLicense](algovoi_co_uk/apis/atb_license.py)

<details>
<summary><code>def activate_atb_license_activate_post(body: ActivateRequest | ActivateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ActivateResponse, ActivateAtbLicenseActivatePostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Issue a Falcon-signed activation token for an atb-zkp-service operator.

The returned token must be verified by the container against the AlgoVoi
license public key before the service will start. Tokens are bound to the
operator's DID and nonce — replay of a stolen token fails nonce validation
on the container side.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.atb_license.with_raw_response.activate_atb_license_activate_post(
    ActivateRequest(operator_did="some example string", nonce="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ActivateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ActivateAtbLicenseActivatePostErrorBody
```

**Async**

```python
result = await async_client.atb_license.with_raw_response.activate_atb_license_activate_post(
    ActivateRequest(operator_did="some example string", nonce="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ActivateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ActivateAtbLicenseActivatePostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActivateRequest](algovoi_co_uk/models/activate_request.py) \| [ActivateRequestDict](algovoi_co_uk/models/activate_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[ActivateResponse](algovoi_co_uk/models/activate_response.py), [ActivateAtbLicenseActivatePostErrorBody](algovoi_co_uk/errors/activate_atb_license_activate_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ActivateResponse](algovoi_co_uk/models/activate_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[ActivateAtbLicenseActivatePostErrorBody](algovoi_co_uk/errors/activate_atb_license_activate_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Bazaar

> Source: [Bazaar](algovoi_co_uk/apis/bazaar.py)

<details>
<summary><code>def discovery_resources_discovery_resources_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Return the Bazaar-shaped list of x402-payable resources on this
facilitator. See module docstring for schema + scope.

The Agent Trust Bench has its own Bazaar surface at
https://agent-trust-bench.algovoi.co.uk/discovery/resources since
the bench was extracted to its own service on VM4 (2026-05-09).
This gateway's catalog is now scoped to tenant resources only;
bench resources are advertised by the bench's own discovery
endpoint as the canonical source. A `related_facilitators` hint
points Bazaar crawlers at the bench so cross-facilitator
discovery still works.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bazaar.with_raw_response.discovery_resources_discovery_resources_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.bazaar.with_raw_response.discovery_resources_discovery_resources_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Mandate

> Source: [Mandate](algovoi_co_uk/apis/mandate.py)

<details>
<summary><code>def mandate_pay_mandate_pay_post(body: MandatePayRequest | MandatePayRequestDict, *, tenant_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MandatePayResponse, MandatePayMandatePayPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Pay for a resource using a mandate JWT.

The mandate JWT is passed as a standard HTTP Bearer token.
No X-Tenant-Id header is required — mandate tokens are cross-tenant.

On success, the mandate's balance_minor is debited and an on-chain transfer
from AlgoVoi's hot wallet to the merchant is executed. The response contains
a signed access_token granting access to the resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mandate.with_raw_response.mandate_pay_mandate_pay_post(
    MandatePayRequest(
        tenant_id=UUID("00000000-0000-0000-0000-000000000000"), resource_id=UUID("00000000-0000-0000-0000-000000000000")
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MandatePayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MandatePayMandatePayPostErrorBody
```

**Async**

```python
result = await async_client.mandate.with_raw_response.mandate_pay_mandate_pay_post(
    MandatePayRequest(
        tenant_id=UUID("00000000-0000-0000-0000-000000000000"), resource_id=UUID("00000000-0000-0000-0000-000000000000")
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MandatePayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MandatePayMandatePayPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MandatePayRequest](algovoi_co_uk/models/mandate_pay_request.py) \| [MandatePayRequestDict](algovoi_co_uk/models/mandate_pay_request.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[MandatePayResponse](algovoi_co_uk/models/mandate_pay_response.py), [MandatePayMandatePayPostErrorBody](algovoi_co_uk/errors/mandate_pay_mandate_pay_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[MandatePayResponse](algovoi_co_uk/models/mandate_pay_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[MandatePayMandatePayPostErrorBody](algovoi_co_uk/errors/mandate_pay_mandate_pay_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MandatePortal

> Source: [MandatePortal](algovoi_co_uk/apis/mandate_portal.py)

<details>
<summary><code>def get_mandate_portal_mandate_portal_mandate_id_get(mandate_id: UUID, *, include_token: bool | None = True, tenant_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MandatePortalResponse, GetMandatePortalMandatePortalMandateIdGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Load public portal view for a mandate.

Returns balance, status, JWT token (if active), and last 10 charges.
The mandate_id is the user's credential — treat it like an account number.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mandate_portal.with_raw_response.get_mandate_portal_mandate_portal_mandate_id_get(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MandatePortalResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMandatePortalMandatePortalMandateIdGetErrorBody
```

**Async**

```python
result = await async_client.mandate_portal.with_raw_response.get_mandate_portal_mandate_portal_mandate_id_get(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MandatePortalResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMandatePortalMandatePortalMandateIdGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>mandate_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>include_token</code> | <code>bool \| None</code> | Include JWT token in response<br>**Default**: <code>True</code> |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[MandatePortalResponse](algovoi_co_uk/models/mandate_portal_response.py), [GetMandatePortalMandatePortalMandateIdGetErrorBody](algovoi_co_uk/errors/get_mandate_portal_mandate_portal_mandate_id_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[MandatePortalResponse](algovoi_co_uk/models/mandate_portal_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetMandatePortalMandatePortalMandateIdGetErrorBody](algovoi_co_uk/errors/get_mandate_portal_mandate_portal_mandate_id_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def portal_topup_capture_mandate_portal_mandate_id_topup_capture_post(mandate_id: UUID, token: str, *, tenant_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TopupCaptureResponse, PortalTopupCaptureMandatePortalMandateIdTopupCapturePostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Capture a PayPal payment after buyer approval.

Idempotent — safe to call again if the first attempt timed out.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mandate_portal.with_raw_response.portal_topup_capture_mandate_portal_mandate_id_topup_capture_post(
    UUID("00000000-0000-0000-0000-000000000000"), "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TopupCaptureResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PortalTopupCaptureMandatePortalMandateIdTopupCapturePostErrorBody
```

**Async**

```python
result = await async_client.mandate_portal.with_raw_response.portal_topup_capture_mandate_portal_mandate_id_topup_capture_post(
    UUID("00000000-0000-0000-0000-000000000000"), "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TopupCaptureResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PortalTopupCaptureMandatePortalMandateIdTopupCapturePostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>mandate_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>token</code> | <code>str</code> | PayPal order token |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[TopupCaptureResponse](algovoi_co_uk/models/topup_capture_response.py), [PortalTopupCaptureMandatePortalMandateIdTopupCapturePostErrorBody](algovoi_co_uk/errors/portal_topup_capture_mandate_portal_mandate_id_topup_capture_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TopupCaptureResponse](algovoi_co_uk/models/topup_capture_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[PortalTopupCaptureMandatePortalMandateIdTopupCapturePostErrorBody](algovoi_co_uk/errors/portal_topup_capture_mandate_portal_mandate_id_topup_capture_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post(mandate_id: UUID, body: TopupInitiateRequest | TopupInitiateRequestDict, *, tenant_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TopupInitiateResponse, PortalTopupInitiateMandatePortalMandateIdTopupInitiatePostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiate a PayPal top-up for a mandate.

Returns an approval_url — redirect the user's browser there.
After approval, PayPal redirects to return_url with ?token=.
Then call POST /topup/capture with that token.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mandate_portal.with_raw_response.portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post(
    UUID("00000000-0000-0000-0000-000000000000"),
    TopupInitiateRequest(amount_minor=1, return_url="some example string", cancel_url="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TopupInitiateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PortalTopupInitiateMandatePortalMandateIdTopupInitiatePostErrorBody
```

**Async**

```python
result = await async_client.mandate_portal.with_raw_response.portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post(
    UUID("00000000-0000-0000-0000-000000000000"),
    TopupInitiateRequest(amount_minor=1, return_url="some example string", cancel_url="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TopupInitiateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PortalTopupInitiateMandatePortalMandateIdTopupInitiatePostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>mandate_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>body</code> | <code>[TopupInitiateRequest](algovoi_co_uk/models/topup_initiate_request.py) \| [TopupInitiateRequestDict](algovoi_co_uk/models/topup_initiate_request.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[TopupInitiateResponse](algovoi_co_uk/models/topup_initiate_response.py), [PortalTopupInitiateMandatePortalMandateIdTopupInitiatePostErrorBody](algovoi_co_uk/errors/portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TopupInitiateResponse](algovoi_co_uk/models/topup_initiate_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[PortalTopupInitiateMandatePortalMandateIdTopupInitiatePostErrorBody](algovoi_co_uk/errors/portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MeshFederation

> Source: [MeshFederation](algovoi_co_uk/apis/mesh_federation.py)

<details>
<summary><code>def info_suite_store_mesh_fed_info_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unauthenticated liveness probe the installer hits before provisioning.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mesh_federation.with_raw_response.info_suite_store_mesh_fed_info_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.mesh_federation.with_raw_response.info_suite_store_mesh_fed_info_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def provision_suite_store_mesh_fed_provision_post(body: ProvisionRequest | ProvisionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], ProvisionSuiteStoreMeshFedProvisionPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Return `{cert_b64, kid, expires_at, namespace, wheelhouse_hint}` for a valid customer licence.

403 if the licence is missing/expired/revoked/not entitled; 502 if fulfilment is unreachable.
Rate-limited by the gateway's global per-IP limiter; the licence check is the real control.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mesh_federation.with_raw_response.provision_suite_store_mesh_fed_provision_post(
    ProvisionRequest(
        license_key="some example string", fed_pub_b64="some example string", namespace="some example string"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ProvisionSuiteStoreMeshFedProvisionPostErrorBody
```

**Async**

```python
result = await async_client.mesh_federation.with_raw_response.provision_suite_store_mesh_fed_provision_post(
    ProvisionRequest(
        license_key="some example string", fed_pub_b64="some example string", namespace="some example string"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ProvisionSuiteStoreMeshFedProvisionPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ProvisionRequest](algovoi_co_uk/models/provision_request.py) \| [ProvisionRequestDict](algovoi_co_uk/models/provision_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;dict&#91;str, Any&#93;, [ProvisionSuiteStoreMeshFedProvisionPostErrorBody](algovoi_co_uk/errors/provision_suite_store_mesh_fed_provision_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[ProvisionSuiteStoreMeshFedProvisionPostErrorBody](algovoi_co_uk/errors/provision_suite_store_mesh_fed_provision_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Mpp

> Source: [Mpp](algovoi_co_uk/apis/mpp.py)

<details>
<summary><code>def delete_mpp_probe(*, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, DeleteMppProbeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Discovery probe + operator-level paid resource.

No Authorization header → 402 + WWW-Authenticate: Payment challenge.
Authorization: Payment → verify on-chain → 200 receipt.

Payment goes to the AlgoVoi operator address (not a tenant). No DB
session needed — facilitator verifies on-chain; receipt is logged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mpp.with_raw_response.delete_mpp_probe()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMppProbeErrorBody
```

**Async**

```python
result = await async_client.mpp.with_raw_response.delete_mpp_probe()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMppProbeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>dict&#91;str, Any&#93; \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [DeleteMppProbeErrorBody](algovoi_co_uk/errors/delete_mpp_probe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[DeleteMppProbeErrorBody](algovoi_co_uk/errors/delete_mpp_probe_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[RawError](algovoi_co_uk/core/results.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_mpp_sub_by_resource_id(resource_id: str, *, tenant_id: UUID | None = None, authorization: str | None = None, idempotency_key: str | None = None, x_tenant_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, GetMppSubByResourceIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

MPP subscription gate (API key auth).

No proof → 402 + intent="subscription" challenge with periodCount/periodUnit.
Credential present → verify authority tx → create MppSubscription → return subscriptionId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mpp.with_raw_response.get_mpp_sub_by_resource_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMppSubByResourceIdErrorBody
```

**Async**

```python
result = await async_client.mpp.with_raw_response.get_mpp_sub_by_resource_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMppSubByResourceIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_id</code> | <code>str</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>idempotency_key</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [GetMppSubByResourceIdErrorBody](algovoi_co_uk/errors/get_mpp_sub_by_resource_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetMppSubByResourceIdErrorBody](algovoi_co_uk/errors/get_mpp_sub_by_resource_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[RawError](algovoi_co_uk/core/results.py)</code> |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def head_mpp_probe(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, HeadMppProbeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Discovery probe + operator-level paid resource.

No Authorization header → 402 + WWW-Authenticate: Payment challenge.
Authorization: Payment → verify on-chain → 200 receipt.

Payment goes to the AlgoVoi operator address (not a tenant). No DB
session needed — facilitator verifies on-chain; receipt is logged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mpp.with_raw_response.head_mpp_probe()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type HeadMppProbeErrorBody
```

**Async**

```python
result = await async_client.mpp.with_raw_response.head_mpp_probe()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type HeadMppProbeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;None, [HeadMppProbeErrorBody](algovoi_co_uk/errors/head_mpp_probe_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[HeadMppProbeErrorBody](algovoi_co_uk/errors/head_mpp_probe_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[RawError](algovoi_co_uk/core/results.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def mpp_challenge_mpp_challenge_post(body: MppChallengeRequest | MppChallengeRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MppChallengeResponse, MppChallengeMppChallengePostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Explicit challenge pre-fetch for MPP agents that want to obtain a
challenge token before building their payment transaction.

Returns the same challenge object that GET /mpp/{resource_id} returns
in its 401 body, allowing agents to pipeline challenge fetch → pay →
proof submission without the round-trip to the resource endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mpp.with_raw_response.mpp_challenge_mpp_challenge_post(
    MppChallengeRequest(resource_id="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MppChallengeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MppChallengeMppChallengePostErrorBody
```

**Async**

```python
result = await async_client.mpp.with_raw_response.mpp_challenge_mpp_challenge_post(
    MppChallengeRequest(resource_id="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MppChallengeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MppChallengeMppChallengePostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MppChallengeRequest](algovoi_co_uk/models/mpp_challenge_request.py) \| [MppChallengeRequestDict](algovoi_co_uk/models/mpp_challenge_request.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[MppChallengeResponse](algovoi_co_uk/models/mpp_challenge_response.py), [MppChallengeMppChallengePostErrorBody](algovoi_co_uk/errors/mpp_challenge_mpp_challenge_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[MppChallengeResponse](algovoi_co_uk/models/mpp_challenge_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[MppChallengeMppChallengePostErrorBody](algovoi_co_uk/errors/mpp_challenge_mpp_challenge_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def mpp_probe_mpp_probe_delete(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, MppProbeMppProbeDeleteErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Discovery probe + operator-level paid resource.

No Authorization header → 402 + WWW-Authenticate: Payment challenge.
Authorization: Payment → verify on-chain → 200 receipt.

Payment goes to the AlgoVoi operator address (not a tenant). No DB
session needed — facilitator verifies on-chain; receipt is logged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mpp.with_raw_response.mpp_probe_mpp_probe_delete()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MppProbeMppProbeDeleteErrorBody
```

**Async**

```python
result = await async_client.mpp.with_raw_response.mpp_probe_mpp_probe_delete()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MppProbeMppProbeDeleteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [MppProbeMppProbeDeleteErrorBody](algovoi_co_uk/errors/mpp_probe_mpp_probe_delete_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[MppProbeMppProbeDeleteErrorBody](algovoi_co_uk/errors/mpp_probe_mpp_probe_delete_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[RawError](algovoi_co_uk/core/results.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def mpp_resource_mpp_resource_id_get(resource_id: str, *, tenant_id: UUID | None = None, authorization: str | None = None, x_tenant_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, MppResourceMppResourceIdGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

IETF draft-httpauth-payment resource gate.

No Authorization header → HTTP 401 + WWW-Authenticate: Payment challenge.
Authorization: Payment → validate challenge echo → verify on-chain → HTTP 200.

The x402 /protected/{resource_id} endpoint is completely unchanged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mpp.with_raw_response.mpp_resource_mpp_resource_id_get("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MppResourceMppResourceIdGetErrorBody
```

**Async**

```python
result = await async_client.mpp.with_raw_response.mpp_resource_mpp_resource_id_get("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MppResourceMppResourceIdGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_id</code> | <code>str</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [MppResourceMppResourceIdGetErrorBody](algovoi_co_uk/errors/mpp_resource_mpp_resource_id_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[MppResourceMppResourceIdGetErrorBody](algovoi_co_uk/errors/mpp_resource_mpp_resource_id_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[RawError](algovoi_co_uk/core/results.py)</code> |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def mpp_subscription_resource_mpp_sub_resource_id_post(resource_id: str, *, tenant_id: UUID | None = None, authorization: str | None = None, idempotency_key: str | None = None, x_tenant_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, MppSubscriptionResourceMppSubResourceIdPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

MPP subscription gate (API key auth).

No proof → 402 + intent="subscription" challenge with periodCount/periodUnit.
Credential present → verify authority tx → create MppSubscription → return subscriptionId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mpp.with_raw_response.mpp_subscription_resource_mpp_sub_resource_id_post("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MppSubscriptionResourceMppSubResourceIdPostErrorBody
```

**Async**

```python
result = await async_client.mpp.with_raw_response.mpp_subscription_resource_mpp_sub_resource_id_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MppSubscriptionResourceMppSubResourceIdPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_id</code> | <code>str</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>idempotency_key</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [MppSubscriptionResourceMppSubResourceIdPostErrorBody](algovoi_co_uk/errors/mpp_subscription_resource_mpp_sub_resource_id_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[MppSubscriptionResourceMppSubResourceIdPostErrorBody](algovoi_co_uk/errors/mpp_subscription_resource_mpp_sub_resource_id_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[RawError](algovoi_co_uk/core/results.py)</code> |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def mpp_verify_receipt_mpp_verify_receipt_post(body: PayableReceiptVerifyRequest | PayableReceiptVerifyRequestDict, *, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, MppVerifyReceiptMppVerifyReceiptPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mpp.with_raw_response.mpp_verify_receipt_mpp_verify_receipt_post(
    PayableReceiptVerifyRequest(jws="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MppVerifyReceiptMppVerifyReceiptPostErrorBody
```

**Async**

```python
result = await async_client.mpp.with_raw_response.mpp_verify_receipt_mpp_verify_receipt_post(
    PayableReceiptVerifyRequest(jws="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MppVerifyReceiptMppVerifyReceiptPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PayableReceiptVerifyRequest](algovoi_co_uk/models/payable_receipt_verify_request.py) \| [PayableReceiptVerifyRequestDict](algovoi_co_uk/models/payable_receipt_verify_request.py)</code> | The request body. |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [MppVerifyReceiptMppVerifyReceiptPostErrorBody](algovoi_co_uk/errors/mpp_verify_receipt_mpp_verify_receipt_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[MppVerifyReceiptMppVerifyReceiptPostErrorBody](algovoi_co_uk/errors/mpp_verify_receipt_mpp_verify_receipt_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def mpp_verify_rfc9421_mpp_verify_rfc9421_post(body: PayableRfc9421VerifyRequest | PayableRfc9421VerifyRequestDict, *, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, MppVerifyRfc9421MppVerifyRfc9421PostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mpp.with_raw_response.mpp_verify_rfc9421_mpp_verify_rfc9421_post(
    PayableRfc9421VerifyRequest(
        method="some example string",
        authority="some example string",
        path="some example string",
        headers={"key": "some example string"},
        public_key_hex="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MppVerifyRfc9421MppVerifyRfc9421PostErrorBody
```

**Async**

```python
result = await async_client.mpp.with_raw_response.mpp_verify_rfc9421_mpp_verify_rfc9421_post(
    PayableRfc9421VerifyRequest(
        method="some example string",
        authority="some example string",
        path="some example string",
        headers={"key": "some example string"},
        public_key_hex="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MppVerifyRfc9421MppVerifyRfc9421PostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PayableRfc9421VerifyRequest](algovoi_co_uk/models/payable_rfc9421_verify_request.py) \| [PayableRfc9421VerifyRequestDict](algovoi_co_uk/models/payable_rfc9421_verify_request.py)</code> | The request body. |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [MppVerifyRfc9421MppVerifyRfc9421PostErrorBody](algovoi_co_uk/errors/mpp_verify_rfc9421_mpp_verify_rfc9421_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[MppVerifyRfc9421MppVerifyRfc9421PostErrorBody](algovoi_co_uk/errors/mpp_verify_rfc9421_mpp_verify_rfc9421_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def options_mpp_probe(*, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, OptionsMppProbeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Discovery probe + operator-level paid resource.

No Authorization header → 402 + WWW-Authenticate: Payment challenge.
Authorization: Payment → verify on-chain → 200 receipt.

Payment goes to the AlgoVoi operator address (not a tenant). No DB
session needed — facilitator verifies on-chain; receipt is logged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mpp.with_raw_response.options_mpp_probe()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type OptionsMppProbeErrorBody
```

**Async**

```python
result = await async_client.mpp.with_raw_response.options_mpp_probe()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type OptionsMppProbeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>dict&#91;str, Any&#93; \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [OptionsMppProbeErrorBody](algovoi_co_uk/errors/options_mpp_probe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[OptionsMppProbeErrorBody](algovoi_co_uk/errors/options_mpp_probe_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[RawError](algovoi_co_uk/core/results.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_mpp_probe(*, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, PatchMppProbeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Discovery probe + operator-level paid resource.

No Authorization header → 402 + WWW-Authenticate: Payment challenge.
Authorization: Payment → verify on-chain → 200 receipt.

Payment goes to the AlgoVoi operator address (not a tenant). No DB
session needed — facilitator verifies on-chain; receipt is logged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mpp.with_raw_response.patch_mpp_probe()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchMppProbeErrorBody
```

**Async**

```python
result = await async_client.mpp.with_raw_response.patch_mpp_probe()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchMppProbeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>dict&#91;str, Any&#93; \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [PatchMppProbeErrorBody](algovoi_co_uk/errors/patch_mpp_probe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[PatchMppProbeErrorBody](algovoi_co_uk/errors/patch_mpp_probe_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[RawError](algovoi_co_uk/core/results.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_mpp_probe(*, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, PostMppProbeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Discovery probe + operator-level paid resource.

No Authorization header → 402 + WWW-Authenticate: Payment challenge.
Authorization: Payment → verify on-chain → 200 receipt.

Payment goes to the AlgoVoi operator address (not a tenant). No DB
session needed — facilitator verifies on-chain; receipt is logged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mpp.with_raw_response.post_mpp_probe()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostMppProbeErrorBody
```

**Async**

```python
result = await async_client.mpp.with_raw_response.post_mpp_probe()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostMppProbeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>dict&#91;str, Any&#93; \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [PostMppProbeErrorBody](algovoi_co_uk/errors/post_mpp_probe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[PostMppProbeErrorBody](algovoi_co_uk/errors/post_mpp_probe_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[RawError](algovoi_co_uk/core/results.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_mpp_probe(*, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, PutMppProbeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Discovery probe + operator-level paid resource.

No Authorization header → 402 + WWW-Authenticate: Payment challenge.
Authorization: Payment → verify on-chain → 200 receipt.

Payment goes to the AlgoVoi operator address (not a tenant). No DB
session needed — facilitator verifies on-chain; receipt is logged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mpp.with_raw_response.put_mpp_probe()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMppProbeErrorBody
```

**Async**

```python
result = await async_client.mpp.with_raw_response.put_mpp_probe()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMppProbeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>dict&#91;str, Any&#93; \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [PutMppProbeErrorBody](algovoi_co_uk/errors/put_mpp_probe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[PutMppProbeErrorBody](algovoi_co_uk/errors/put_mpp_probe_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[RawError](algovoi_co_uk/core/results.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Payable

> Source: [Payable](algovoi_co_uk/apis/payable.py)

<details>
<summary><code>def negotiate_capabilities_pay_v1_negotiate_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.payable.with_raw_response.negotiate_capabilities_pay_v1_negotiate_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.payable.with_raw_response.negotiate_capabilities_pay_v1_negotiate_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def negotiate_pay_v1_negotiate_post(body: NegotiateRequest | NegotiateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, NegotiatePayV1NegotiatePostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.payable.with_raw_response.negotiate_pay_v1_negotiate_post(NegotiateRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type NegotiatePayV1NegotiatePostErrorBody
```

**Async**

```python
result = await async_client.payable.with_raw_response.negotiate_pay_v1_negotiate_post(NegotiateRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type NegotiatePayV1NegotiatePostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NegotiateRequest](algovoi_co_uk/models/negotiate_request.py) \| [NegotiateRequestDict](algovoi_co_uk/models/negotiate_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [NegotiatePayV1NegotiatePostErrorBody](algovoi_co_uk/errors/negotiate_pay_v1_negotiate_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[NegotiatePayV1NegotiatePostErrorBody](algovoi_co_uk/errors/negotiate_pay_v1_negotiate_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def pay_compliance_receipt_pay_v1_compliance_receipt_post(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.payable.with_raw_response.pay_compliance_receipt_pay_v1_compliance_receipt_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.payable.with_raw_response.pay_compliance_receipt_pay_v1_compliance_receipt_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def pay_screen_url_pay_v1_screen_url_post(body: PayableUrlScreenRequest | PayableUrlScreenRequestDict, *, x_payment: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, PayScreenUrlPayV1ScreenUrlPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.payable.with_raw_response.pay_screen_url_pay_v1_screen_url_post(
    PayableUrlScreenRequest(url="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PayScreenUrlPayV1ScreenUrlPostErrorBody
```

**Async**

```python
result = await async_client.payable.with_raw_response.pay_screen_url_pay_v1_screen_url_post(
    PayableUrlScreenRequest(url="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PayScreenUrlPayV1ScreenUrlPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PayableUrlScreenRequest](algovoi_co_uk/models/payable_url_screen_request.py) \| [PayableUrlScreenRequestDict](algovoi_co_uk/models/payable_url_screen_request.py)</code> | The request body. |
| <code>x_payment</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [PayScreenUrlPayV1ScreenUrlPostErrorBody](algovoi_co_uk/errors/pay_screen_url_pay_v1_screen_url_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[PayScreenUrlPayV1ScreenUrlPostErrorBody](algovoi_co_uk/errors/pay_screen_url_pay_v1_screen_url_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>dict&#91;str, Any&#93;</code> |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def pay_verify_receipt_pay_v1_verify_receipt_post(body: PayableReceiptVerifyRequest | PayableReceiptVerifyRequestDict, *, x_payment: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, PayVerifyReceiptPayV1VerifyReceiptPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.payable.with_raw_response.pay_verify_receipt_pay_v1_verify_receipt_post(
    PayableReceiptVerifyRequest(jws="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PayVerifyReceiptPayV1VerifyReceiptPostErrorBody
```

**Async**

```python
result = await async_client.payable.with_raw_response.pay_verify_receipt_pay_v1_verify_receipt_post(
    PayableReceiptVerifyRequest(jws="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PayVerifyReceiptPayV1VerifyReceiptPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PayableReceiptVerifyRequest](algovoi_co_uk/models/payable_receipt_verify_request.py) \| [PayableReceiptVerifyRequestDict](algovoi_co_uk/models/payable_receipt_verify_request.py)</code> | The request body. |
| <code>x_payment</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [PayVerifyReceiptPayV1VerifyReceiptPostErrorBody](algovoi_co_uk/errors/pay_verify_receipt_pay_v1_verify_receipt_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[PayVerifyReceiptPayV1VerifyReceiptPostErrorBody](algovoi_co_uk/errors/pay_verify_receipt_pay_v1_verify_receipt_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>dict&#91;str, Any&#93;</code> |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def pay_verify_rfc9421_pay_v1_verify_rfc9421_post(body: PayableRfc9421VerifyRequest | PayableRfc9421VerifyRequestDict, *, x_payment: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, PayVerifyRfc9421PayV1VerifyRfc9421PostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.payable.with_raw_response.pay_verify_rfc9421_pay_v1_verify_rfc9421_post(
    PayableRfc9421VerifyRequest(
        method="some example string",
        authority="some example string",
        path="some example string",
        headers={"key": "some example string"},
        public_key_hex="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PayVerifyRfc9421PayV1VerifyRfc9421PostErrorBody
```

**Async**

```python
result = await async_client.payable.with_raw_response.pay_verify_rfc9421_pay_v1_verify_rfc9421_post(
    PayableRfc9421VerifyRequest(
        method="some example string",
        authority="some example string",
        path="some example string",
        headers={"key": "some example string"},
        public_key_hex="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PayVerifyRfc9421PayV1VerifyRfc9421PostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PayableRfc9421VerifyRequest](algovoi_co_uk/models/payable_rfc9421_verify_request.py) \| [PayableRfc9421VerifyRequestDict](algovoi_co_uk/models/payable_rfc9421_verify_request.py)</code> | The request body. |
| <code>x_payment</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [PayVerifyRfc9421PayV1VerifyRfc9421PostErrorBody](algovoi_co_uk/errors/pay_verify_rfc9421_pay_v1_verify_rfc9421_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[PayVerifyRfc9421PayV1VerifyRfc9421PostErrorBody](algovoi_co_uk/errors/pay_verify_rfc9421_pay_v1_verify_rfc9421_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>dict&#91;str, Any&#93;</code> |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def payable_index_pay_v1_index_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.payable.with_raw_response.payable_index_pay_v1_index_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.payable.with_raw_response.payable_index_pay_v1_index_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def probe_compliance_pay_v1_compliance_receipt_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.payable.with_raw_response.probe_compliance_pay_v1_compliance_receipt_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.payable.with_raw_response.probe_compliance_pay_v1_compliance_receipt_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def probe_receipt_pay_v1_verify_receipt_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.payable.with_raw_response.probe_receipt_pay_v1_verify_receipt_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.payable.with_raw_response.probe_receipt_pay_v1_verify_receipt_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def probe_rfc9421_pay_v1_verify_rfc9421_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.payable.with_raw_response.probe_rfc9421_pay_v1_verify_rfc9421_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.payable.with_raw_response.probe_rfc9421_pay_v1_verify_rfc9421_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def probe_url_screen_pay_v1_screen_url_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.payable.with_raw_response.probe_url_screen_pay_v1_screen_url_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.payable.with_raw_response.probe_url_screen_pay_v1_screen_url_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## PayableA2A

> Source: [PayableA2A](algovoi_co_uk/apis/payable_a2_a.py)

<details>
<summary><code>def a2a_jsonrpc_a2a_post(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.payable_a2_a.with_raw_response.a2a_jsonrpc_a2a_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.payable_a2_a.with_raw_response.a2a_jsonrpc_a2a_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## PayableIdentity

> Source: [PayableIdentity](algovoi_co_uk/apis/payable_identity.py)

<details>
<summary><code>def verify_receipt_post_v1_receipt_verify_post(body: ReceiptVerifyRequest | ReceiptVerifyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApi, VerifyReceiptPostV1ReceiptVerifyPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.payable_identity.with_raw_response.verify_receipt_post_v1_receipt_verify_post(
    ReceiptVerifyRequest(jws="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApi
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyReceiptPostV1ReceiptVerifyPostErrorBody
```

**Async**

```python
result = await async_client.payable_identity.with_raw_response.verify_receipt_post_v1_receipt_verify_post(
    ReceiptVerifyRequest(jws="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApi
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyReceiptPostV1ReceiptVerifyPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ReceiptVerifyRequest](algovoi_co_uk/models/receipt_verify_request.py) \| [ReceiptVerifyRequestDict](algovoi_co_uk/models/receipt_verify_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApi](algovoi_co_uk/models/receipt_verify_response_algo_voi_payable_core_payable_identity_api.py), [VerifyReceiptPostV1ReceiptVerifyPostErrorBody](algovoi_co_uk/errors/verify_receipt_post_v1_receipt_verify_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApi](algovoi_co_uk/models/receipt_verify_response_algo_voi_payable_core_payable_identity_api.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[VerifyReceiptPostV1ReceiptVerifyPostErrorBody](algovoi_co_uk/errors/verify_receipt_post_v1_receipt_verify_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PublicResource

> Source: [PublicResource](algovoi_co_uk/apis/public_resource.py)

<details>
<summary><code>def public_resource_r_tenant_short_id_resource_id_get(tenant_short_id: str, resource_id: str, *, x_payment: str | None = None, payment_signature: str | None = None, x_atb_credential: str | None = None, x_atb_zk_credential: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, PublicResourceRTenantShortIdResourceIdGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Public, tenant-scoped x402 resource endpoint. See module docstring.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.public_resource.with_raw_response.public_resource_r_tenant_short_id_resource_id_get(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublicResourceRTenantShortIdResourceIdGetErrorBody
```

**Async**

```python
result = await async_client.public_resource.with_raw_response.public_resource_r_tenant_short_id_resource_id_get(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublicResourceRTenantShortIdResourceIdGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tenant_short_id</code> | <code>str</code> | Value sent with the request. |
| <code>resource_id</code> | <code>str</code> | Value sent with the request. |
| <code>x_payment</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>payment_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_atb_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_atb_zk_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [PublicResourceRTenantShortIdResourceIdGetErrorBody](algovoi_co_uk/errors/public_resource_r_tenant_short_id_resource_id_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[PublicResourceRTenantShortIdResourceIdGetErrorBody](algovoi_co_uk/errors/public_resource_r_tenant_short_id_resource_id_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402, 404 | <code>[RawError](algovoi_co_uk/core/results.py)</code> |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Recurr

> Source: [Recurr](algovoi_co_uk/apis/recurr.py)

<details>
<summary><code>def challenge_endpoint_v1_recurr_auth_challenge_post(body: ChallengeRequest | ChallengeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ChallengeResponse, ChallengeEndpointV1RecurrAuthChallengePostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurr.with_raw_response.challenge_endpoint_v1_recurr_auth_challenge_post(
    ChallengeRequest(chain="some example string", wallet_address="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ChallengeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ChallengeEndpointV1RecurrAuthChallengePostErrorBody
```

**Async**

```python
result = await async_client.recurr.with_raw_response.challenge_endpoint_v1_recurr_auth_challenge_post(
    ChallengeRequest(chain="some example string", wallet_address="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ChallengeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ChallengeEndpointV1RecurrAuthChallengePostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ChallengeRequest](algovoi_co_uk/models/challenge_request.py) \| [ChallengeRequestDict](algovoi_co_uk/models/challenge_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[ChallengeResponse](algovoi_co_uk/models/challenge_response.py), [ChallengeEndpointV1RecurrAuthChallengePostErrorBody](algovoi_co_uk/errors/challenge_endpoint_v1_recurr_auth_challenge_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ChallengeResponse](algovoi_co_uk/models/challenge_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[ChallengeEndpointV1RecurrAuthChallengePostErrorBody](algovoi_co_uk/errors/challenge_endpoint_v1_recurr_auth_challenge_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def my_invoices_v1_recurr_me_invoices_get(*, subscription_id: UUID | None = None, limit: int | None = 50, offset: int | None = 0, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[SubscriptionInvoiceResponse], MyInvoicesV1RecurrMeInvoicesGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurr.with_raw_response.my_invoices_v1_recurr_me_invoices_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[SubscriptionInvoiceResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MyInvoicesV1RecurrMeInvoicesGetErrorBody
```

**Async**

```python
result = await async_client.recurr.with_raw_response.my_invoices_v1_recurr_me_invoices_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[SubscriptionInvoiceResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MyInvoicesV1RecurrMeInvoicesGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscription_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>0</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;list&#91;[SubscriptionInvoiceResponse](algovoi_co_uk/models/subscription_invoice_response.py)&#93;, [MyInvoicesV1RecurrMeInvoicesGetErrorBody](algovoi_co_uk/errors/my_invoices_v1_recurr_me_invoices_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[SubscriptionInvoiceResponse](algovoi_co_uk/models/subscription_invoice_response.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[MyInvoicesV1RecurrMeInvoicesGetErrorBody](algovoi_co_uk/errors/my_invoices_v1_recurr_me_invoices_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post(subscription_id: UUID, *, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SubscriptionResponse, MySubscriptionCancelV1RecurrMeSubscriptionsSubscriptionIdCancelPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurr.with_raw_response.my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MySubscriptionCancelV1RecurrMeSubscriptionsSubscriptionIdCancelPostErrorBody
```

**Async**

```python
result = await async_client.recurr.with_raw_response.my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MySubscriptionCancelV1RecurrMeSubscriptionsSubscriptionIdCancelPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscription_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py), [MySubscriptionCancelV1RecurrMeSubscriptionsSubscriptionIdCancelPostErrorBody](algovoi_co_uk/errors/my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[MySubscriptionCancelV1RecurrMeSubscriptionsSubscriptionIdCancelPostErrorBody](algovoi_co_uk/errors/my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get(subscription_id: UUID, *, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SubscriptionResponse, MySubscriptionDetailV1RecurrMeSubscriptionsSubscriptionIdGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurr.with_raw_response.my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MySubscriptionDetailV1RecurrMeSubscriptionsSubscriptionIdGetErrorBody
```

**Async**

```python
result = await async_client.recurr.with_raw_response.my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MySubscriptionDetailV1RecurrMeSubscriptionsSubscriptionIdGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscription_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py), [MySubscriptionDetailV1RecurrMeSubscriptionsSubscriptionIdGetErrorBody](algovoi_co_uk/errors/my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[MySubscriptionDetailV1RecurrMeSubscriptionsSubscriptionIdGetErrorBody](algovoi_co_uk/errors/my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def my_subscriptions_v1_recurr_me_subscriptions_get(*, status: str | None = None, limit: int | None = 50, offset: int | None = 0, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[SubscriptionResponse], MySubscriptionsV1RecurrMeSubscriptionsGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cross-tenant. Returns every subscription where the wallet matches a
customer row, regardless of which tenant owns that subscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurr.with_raw_response.my_subscriptions_v1_recurr_me_subscriptions_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[SubscriptionResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MySubscriptionsV1RecurrMeSubscriptionsGetErrorBody
```

**Async**

```python
result = await async_client.recurr.with_raw_response.my_subscriptions_v1_recurr_me_subscriptions_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[SubscriptionResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MySubscriptionsV1RecurrMeSubscriptionsGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>0</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;list&#91;[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py)&#93;, [MySubscriptionsV1RecurrMeSubscriptionsGetErrorBody](algovoi_co_uk/errors/my_subscriptions_v1_recurr_me_subscriptions_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[SubscriptionResponse](algovoi_co_uk/models/subscription_response.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[MySubscriptionsV1RecurrMeSubscriptionsGetErrorBody](algovoi_co_uk/errors/my_subscriptions_v1_recurr_me_subscriptions_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_endpoint_v1_recurr_auth_verify_post(body: VerifyRequest | VerifyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[VerifyResponse, VerifyEndpointV1RecurrAuthVerifyPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurr.with_raw_response.verify_endpoint_v1_recurr_auth_verify_post(
    VerifyRequest(nonce="some example string", signature="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VerifyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyEndpointV1RecurrAuthVerifyPostErrorBody
```

**Async**

```python
result = await async_client.recurr.with_raw_response.verify_endpoint_v1_recurr_auth_verify_post(
    VerifyRequest(nonce="some example string", signature="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VerifyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyEndpointV1RecurrAuthVerifyPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[VerifyRequest](algovoi_co_uk/models/verify_request.py) \| [VerifyRequestDict](algovoi_co_uk/models/verify_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[VerifyResponse](algovoi_co_uk/models/verify_response.py), [VerifyEndpointV1RecurrAuthVerifyPostErrorBody](algovoi_co_uk/errors/verify_endpoint_v1_recurr_auth_verify_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[VerifyResponse](algovoi_co_uk/models/verify_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[VerifyEndpointV1RecurrAuthVerifyPostErrorBody](algovoi_co_uk/errors/verify_endpoint_v1_recurr_auth_verify_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RecurrPublic

> Source: [RecurrPublic](algovoi_co_uk/apis/recurr_public.py)

<details>
<summary><code>def portal_page_recurr_portal_get(*, chain: str | None = "base_mainnet", request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, PortalPageRecurrPortalGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tenant-agnostic customer portal — connect wallet, see all subscriptions
across every merchant who has billed that wallet.

Embeds zero JS framework. Wallets:
- EVM (Base, Tempo, ...): MetaMask injected provider + EIP-191 personal_sign
- Solana: window.solana (Phantom)
- Algorand / VOI: Pera, Defly, Lute (signData with "MX" prefix)
- Stellar: Stellar Wallets Kit (Freighter, Albedo, xBull, Lobstr, Hana, Rabet)
- Hedera: Hedera Wallet Connect (HashPack, Blade, Kabila) via Reown

Security: pre-sale Comet third-pass review (2026-05-07, Task A) caught
that the previous `replace('"', "")` sanitisation of the `chain` query
parameter was insufficient — single quotes and semicolons fell through
into a JS string literal under the legacy 'unsafe-inline' CSP applied
to /recurr/portal, enabling reflected XSS via `?chain='; alert(1);//`.
Replaced with a strict allowlist. The `wc_pid` reflection is also
tightened to a 32-char-hex regex even though it sources from settings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurr_public.with_raw_response.portal_page_recurr_portal_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PortalPageRecurrPortalGetErrorBody
```

**Async**

```python
result = await async_client.recurr_public.with_raw_response.portal_page_recurr_portal_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PortalPageRecurrPortalGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>chain</code> | <code>str \| None</code> | Default chain for wallet-connect<br>**Default**: <code>"base_mainnet"</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;str, [PortalPageRecurrPortalGetErrorBody](algovoi_co_uk/errors/portal_page_recurr_portal_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Successful Response

**On `Failure`**: `error` is <code>[PortalPageRecurrPortalGetErrorBody](algovoi_co_uk/errors/portal_page_recurr_portal_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def public_cancel_commit_recurr_cancel_cancel_secret_post(cancel_secret: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, PublicCancelCommitRecurrCancelCancelSecretPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurr_public.with_raw_response.public_cancel_commit_recurr_cancel_cancel_secret_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublicCancelCommitRecurrCancelCancelSecretPostErrorBody
```

**Async**

```python
result = await async_client.recurr_public.with_raw_response.public_cancel_commit_recurr_cancel_cancel_secret_post(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublicCancelCommitRecurrCancelCancelSecretPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cancel_secret</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;str, [PublicCancelCommitRecurrCancelCancelSecretPostErrorBody](algovoi_co_uk/errors/public_cancel_commit_recurr_cancel_cancel_secret_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Successful Response

**On `Failure`**: `error` is <code>[PublicCancelCommitRecurrCancelCancelSecretPostErrorBody](algovoi_co_uk/errors/public_cancel_commit_recurr_cancel_cancel_secret_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def public_cancel_page_recurr_cancel_cancel_secret_get(cancel_secret: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, PublicCancelPageRecurrCancelCancelSecretGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurr_public.with_raw_response.public_cancel_page_recurr_cancel_cancel_secret_get(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublicCancelPageRecurrCancelCancelSecretGetErrorBody
```

**Async**

```python
result = await async_client.recurr_public.with_raw_response.public_cancel_page_recurr_cancel_cancel_secret_get(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublicCancelPageRecurrCancelCancelSecretGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cancel_secret</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;str, [PublicCancelPageRecurrCancelCancelSecretGetErrorBody](algovoi_co_uk/errors/public_cancel_page_recurr_cancel_cancel_secret_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Successful Response

**On `Failure`**: `error` is <code>[PublicCancelPageRecurrCancelCancelSecretGetErrorBody](algovoi_co_uk/errors/public_cancel_page_recurr_cancel_cancel_secret_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Recurring

> Source: [Recurring](algovoi_co_uk/apis/recurring.py)

<details>
<summary><code>def confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post(authority_id: UUID, body: AuthorityConfirmRequest | AuthorityConfirmRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AuthorityResponse, ConfirmAuthorityEndpointV1RecurringAuthoritiesAuthorityIdConfirmPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Mark an authority active after on-chain landing.

The tenant calls this once they (or the AlgoVoi widget) has confirmed
the customer's signed transaction group landed on-chain. `on_chain_address`
carries the chain-specific identifier (e.g. `app:`).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurring.with_raw_response.confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post(
    UUID("00000000-0000-0000-0000-000000000000"), AuthorityConfirmRequest(on_chain_address="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorityResponse
    case Failure(error=error):
        # TODO: Handle 'error' of type ConfirmAuthorityEndpointV1RecurringAuthoritiesAuthorityIdConfirmPostErrorBody
        ...
```

**Async**

```python
result = await async_client.recurring.with_raw_response.confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post(
    UUID("00000000-0000-0000-0000-000000000000"), AuthorityConfirmRequest(on_chain_address="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorityResponse
    case Failure(error=error):
        # TODO: Handle 'error' of type ConfirmAuthorityEndpointV1RecurringAuthoritiesAuthorityIdConfirmPostErrorBody
        ...
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>authority_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>body</code> | <code>[AuthorityConfirmRequest](algovoi_co_uk/models/authority_confirm_request.py) \| [AuthorityConfirmRequestDict](algovoi_co_uk/models/authority_confirm_request.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[AuthorityResponse](algovoi_co_uk/models/authority_response.py), [ConfirmAuthorityEndpointV1RecurringAuthoritiesAuthorityIdConfirmPostErrorBody](algovoi_co_uk/errors/confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AuthorityResponse](algovoi_co_uk/models/authority_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[ConfirmAuthorityEndpointV1RecurringAuthoritiesAuthorityIdConfirmPostErrorBody](algovoi_co_uk/errors/confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_authority_endpoint_v1_recurring_authorities_post(body: AuthorityCreate | AuthorityCreateDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AuthorityCreateResponse, CreateAuthorityEndpointV1RecurringAuthoritiesPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a Tier 2 standing authority for an existing subscription.

Returns the server-recorded authority (status='pending') plus the
chain-specific payload the customer's wallet signs to land the
on-chain authorisation. The AlgoVoi widget consumes the payload;
the customer signs the 6-action atomic group; AlgoVoi confirms the
landing and a separate POST /confirm transitions to 'active'.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurring.with_raw_response.create_authority_endpoint_v1_recurring_authorities_post(
    AuthorityCreate(
        subscription_id=UUID("00000000-0000-0000-0000-000000000000"),
        chain="some example string",
        customer_wallet_address="some example string",
        cap_amount_minor=1,
        cap_period_seconds=1,
        per_cycle_amount_minor=1,
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorityCreateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAuthorityEndpointV1RecurringAuthoritiesPostErrorBody
```

**Async**

```python
result = await async_client.recurring.with_raw_response.create_authority_endpoint_v1_recurring_authorities_post(
    AuthorityCreate(
        subscription_id=UUID("00000000-0000-0000-0000-000000000000"),
        chain="some example string",
        customer_wallet_address="some example string",
        cap_amount_minor=1,
        cap_period_seconds=1,
        per_cycle_amount_minor=1,
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorityCreateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAuthorityEndpointV1RecurringAuthoritiesPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AuthorityCreate](algovoi_co_uk/models/authority_create.py) \| [AuthorityCreateDict](algovoi_co_uk/models/authority_create.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[AuthorityCreateResponse](algovoi_co_uk/models/authority_create_response.py), [CreateAuthorityEndpointV1RecurringAuthoritiesPostErrorBody](algovoi_co_uk/errors/create_authority_endpoint_v1_recurring_authorities_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AuthorityCreateResponse](algovoi_co_uk/models/authority_create_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[CreateAuthorityEndpointV1RecurringAuthoritiesPostErrorBody](algovoi_co_uk/errors/create_authority_endpoint_v1_recurring_authorities_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_authority_endpoint_v1_recurring_authorities_authority_id_get(authority_id: UUID, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AuthorityResponse, GetAuthorityEndpointV1RecurringAuthoritiesAuthorityIdGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurring.with_raw_response.get_authority_endpoint_v1_recurring_authorities_authority_id_get(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuthorityEndpointV1RecurringAuthoritiesAuthorityIdGetErrorBody
```

**Async**

```python
result = await async_client.recurring.with_raw_response.get_authority_endpoint_v1_recurring_authorities_authority_id_get(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuthorityEndpointV1RecurringAuthoritiesAuthorityIdGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>authority_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[AuthorityResponse](algovoi_co_uk/models/authority_response.py), [GetAuthorityEndpointV1RecurringAuthoritiesAuthorityIdGetErrorBody](algovoi_co_uk/errors/get_authority_endpoint_v1_recurring_authorities_authority_id_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AuthorityResponse](algovoi_co_uk/models/authority_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetAuthorityEndpointV1RecurringAuthoritiesAuthorityIdGetErrorBody](algovoi_co_uk/errors/get_authority_endpoint_v1_recurring_authorities_authority_id_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_authorities_endpoint_v1_recurring_authorities_get(*, subscription_id: UUID | None = None, status: str | None = None, limit: int | None = 50, offset: int | None = 0, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[AuthorityResponse], ListAuthoritiesEndpointV1RecurringAuthoritiesGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurring.with_raw_response.list_authorities_endpoint_v1_recurring_authorities_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[AuthorityResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuthoritiesEndpointV1RecurringAuthoritiesGetErrorBody
```

**Async**

```python
result = await async_client.recurring.with_raw_response.list_authorities_endpoint_v1_recurring_authorities_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[AuthorityResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuthoritiesEndpointV1RecurringAuthoritiesGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscription_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>str \| None</code> | Filter by status<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>0</code> |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;list&#91;[AuthorityResponse](algovoi_co_uk/models/authority_response.py)&#93;, [ListAuthoritiesEndpointV1RecurringAuthoritiesGetErrorBody](algovoi_co_uk/errors/list_authorities_endpoint_v1_recurring_authorities_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[AuthorityResponse](algovoi_co_uk/models/authority_response.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[ListAuthoritiesEndpointV1RecurringAuthoritiesGetErrorBody](algovoi_co_uk/errors/list_authorities_endpoint_v1_recurring_authorities_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def manual_pull_endpoint_v1_recurring_pulls_post(body: PullCreate | PullCreateDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AuthorityResponse, ManualPullEndpointV1RecurringPullsPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Manually request a pull cycle. Returns the (unchanged) authority record.

The actual chain-side pull submission is performed by the Sprint 1.5c
cycle reaper (which this endpoint signals via setting
`next_cycle_due_at = now`). For 1.5b this endpoint validates the
request shape and updates next_cycle_due_at; the reaper picks up
on its next sweep.

202 Accepted — the pull will execute on the reaper's next tick, not
synchronously.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurring.with_raw_response.manual_pull_endpoint_v1_recurring_pulls_post(
    PullCreate(authority_id=UUID("00000000-0000-0000-0000-000000000000"), amount_minor=1)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ManualPullEndpointV1RecurringPullsPostErrorBody
```

**Async**

```python
result = await async_client.recurring.with_raw_response.manual_pull_endpoint_v1_recurring_pulls_post(
    PullCreate(authority_id=UUID("00000000-0000-0000-0000-000000000000"), amount_minor=1)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ManualPullEndpointV1RecurringPullsPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PullCreate](algovoi_co_uk/models/pull_create.py) \| [PullCreateDict](algovoi_co_uk/models/pull_create.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[AuthorityResponse](algovoi_co_uk/models/authority_response.py), [ManualPullEndpointV1RecurringPullsPostErrorBody](algovoi_co_uk/errors/manual_pull_endpoint_v1_recurring_pulls_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AuthorityResponse](algovoi_co_uk/models/authority_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[ManualPullEndpointV1RecurringPullsPostErrorBody](algovoi_co_uk/errors/manual_pull_endpoint_v1_recurring_pulls_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post(authority_id: UUID, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AuthorityResponse, PauseAuthorityEndpointV1RecurringAuthoritiesAuthorityIdPausePostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurring.with_raw_response.pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PauseAuthorityEndpointV1RecurringAuthoritiesAuthorityIdPausePostErrorBody
```

**Async**

```python
result = await async_client.recurring.with_raw_response.pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PauseAuthorityEndpointV1RecurringAuthoritiesAuthorityIdPausePostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>authority_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[AuthorityResponse](algovoi_co_uk/models/authority_response.py), [PauseAuthorityEndpointV1RecurringAuthoritiesAuthorityIdPausePostErrorBody](algovoi_co_uk/errors/pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AuthorityResponse](algovoi_co_uk/models/authority_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[PauseAuthorityEndpointV1RecurringAuthoritiesAuthorityIdPausePostErrorBody](algovoi_co_uk/errors/pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post(authority_id: UUID, body: AuthorityResumeRequest | AuthorityResumeRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AuthorityResponse, ResumeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdResumePostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurring.with_raw_response.resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post(
    UUID("00000000-0000-0000-0000-000000000000"), AuthorityResumeRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResumeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdResumePostErrorBody
```

**Async**

```python
result = await async_client.recurring.with_raw_response.resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post(
    UUID("00000000-0000-0000-0000-000000000000"), AuthorityResumeRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResumeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdResumePostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>authority_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>body</code> | <code>[AuthorityResumeRequest](algovoi_co_uk/models/authority_resume_request.py) \| [AuthorityResumeRequestDict](algovoi_co_uk/models/authority_resume_request.py)</code> | The request body. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[AuthorityResponse](algovoi_co_uk/models/authority_response.py), [ResumeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdResumePostErrorBody](algovoi_co_uk/errors/resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AuthorityResponse](algovoi_co_uk/models/authority_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[ResumeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdResumePostErrorBody](algovoi_co_uk/errors/resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post(authority_id: UUID, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AuthorityResponse, RevokeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdRevokePostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurring.with_raw_response.revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdRevokePostErrorBody
```

**Async**

```python
result = await async_client.recurring.with_raw_response.revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdRevokePostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>authority_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[AuthorityResponse](algovoi_co_uk/models/authority_response.py), [RevokeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdRevokePostErrorBody](algovoi_co_uk/errors/revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AuthorityResponse](algovoi_co_uk/models/authority_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[RevokeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdRevokePostErrorBody](algovoi_co_uk/errors/revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RecurringContracts

> Source: [RecurringContracts](algovoi_co_uk/apis/recurring_contracts.py)

<details>
<summary><code>def get_algorand_spending_cap_vault_v1_v1_recurring_contracts_algorand_spending_cap_vault_v1_get(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Return the compiled approval + clear TEAL programs for the hosted-auth
page to construct and sign the vault-deploy ApplicationCreate transaction.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurring_contracts.with_raw_response.get_algorand_spending_cap_vault_v1_v1_recurring_contracts_algorand_spending_cap_vault_v1_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.recurring_contracts.with_raw_response.get_algorand_spending_cap_vault_v1_v1_recurring_contracts_algorand_spending_cap_vault_v1_get()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](algovoi_co_uk/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](algovoi_co_uk/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## RecurringHostedAuth

> Source: [RecurringHostedAuth](algovoi_co_uk/apis/recurring_hosted_auth.py)

<details>
<summary><code>def confirm_token_v1_recurring_auth_token_confirm_post(token: str, body: HostedAuthConfirmRequest | HostedAuthConfirmRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[HostedAuthConfirmResponse, ConfirmTokenV1RecurringAuthTokenConfirmPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Called by recurr.algovoi.co.uk after the customer's wallet has signed and the on-chain transaction has landed. Fires a sanctions screen on the wallet address (pre-activation gate) and writes authority_signed + authority_confirmed audit-chain events. Idempotent: re-confirms with the same on_chain_address return 200 with the existing row; mismatched address returns 409.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurring_hosted_auth.with_raw_response.confirm_token_v1_recurring_auth_token_confirm_post(
    "some example string", HostedAuthConfirmRequest(on_chain_address="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type HostedAuthConfirmResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmTokenV1RecurringAuthTokenConfirmPostErrorBody
```

**Async**

```python
result = await async_client.recurring_hosted_auth.with_raw_response.confirm_token_v1_recurring_auth_token_confirm_post(
    "some example string", HostedAuthConfirmRequest(on_chain_address="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type HostedAuthConfirmResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmTokenV1RecurringAuthTokenConfirmPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[HostedAuthConfirmRequest](algovoi_co_uk/models/hosted_auth_confirm_request.py) \| [HostedAuthConfirmRequestDict](algovoi_co_uk/models/hosted_auth_confirm_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[HostedAuthConfirmResponse](algovoi_co_uk/models/hosted_auth_confirm_response.py), [ConfirmTokenV1RecurringAuthTokenConfirmPostErrorBody](algovoi_co_uk/errors/confirm_token_v1_recurring_auth_token_confirm_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[HostedAuthConfirmResponse](algovoi_co_uk/models/hosted_auth_confirm_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[ConfirmTokenV1RecurringAuthTokenConfirmPostErrorBody](algovoi_co_uk/errors/confirm_token_v1_recurring_auth_token_confirm_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resolve_token_v1_recurring_auth_token_get(token: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[HostedAuthResolveResponse, ResolveTokenV1RecurringAuthTokenGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Public endpoint consumed by recurr.algovoi.co.uk to render the Authority Summary Card. Returns 410 Gone in constant time for any not-found / expired / consumed token to prevent enumeration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recurring_hosted_auth.with_raw_response.resolve_token_v1_recurring_auth_token_get("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type HostedAuthResolveResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResolveTokenV1RecurringAuthTokenGetErrorBody
```

**Async**

```python
result = await async_client.recurring_hosted_auth.with_raw_response.resolve_token_v1_recurring_auth_token_get(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type HostedAuthResolveResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResolveTokenV1RecurringAuthTokenGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;[HostedAuthResolveResponse](algovoi_co_uk/models/hosted_auth_resolve_response.py), [ResolveTokenV1RecurringAuthTokenGetErrorBody](algovoi_co_uk/errors/resolve_token_v1_recurring_auth_token_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[HostedAuthResolveResponse](algovoi_co_uk/models/hosted_auth_resolve_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[ResolveTokenV1RecurringAuthTokenGetErrorBody](algovoi_co_uk/errors/resolve_token_v1_recurring_auth_token_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SuiteStore

> Source: [SuiteStore](algovoi_co_uk/apis/suite_store.py)

<details>
<summary><code>def suite_store_activate_suite_store_order_token_activate_post(token: str, body: ActivateBody | ActivateBodyDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, SuiteStoreActivateSuiteStoreOrderTokenActivatePostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Bind a paid Agent Mesh entitlement to its holder's agent DIDs and mint the licence.

The mesh settles only for a PARTY to a transaction, so the licence must name its holder. We
cannot know that at checkout, hence this step.

Binding is near-permanent by design. Same DIDs => idempotent (re-fetch your licence). Different
DIDs => a rebind, allowed only once every REBIND_COOLDOWN (see the constant): rare enough that no
one can rebind per-counterparty to run a rail, frequent enough to rescue a lost key. A rebind
re-mints the licence bound to the new DIDs under a fresh fulfilment ref and supersedes the old
one in our records. The old licence is offline-verifiable, so this cannot claw back a *stolen*
key already in another party's hands — it restores control after a genuine loss.

The read-then-write runs under SELECT … FOR UPDATE. Without that row lock two concurrent
activations could both observe "not yet bound" and both mint, quietly defeating the whole
control (a TOCTOU race). The lock is load-bearing security, not an optimisation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.suite_store.with_raw_response.suite_store_activate_suite_store_order_token_activate_post(
    "some example string", ActivateBody(agent_dids=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuiteStoreActivateSuiteStoreOrderTokenActivatePostErrorBody
```

**Async**

```python
result = await async_client.suite_store.with_raw_response.suite_store_activate_suite_store_order_token_activate_post(
    "some example string", ActivateBody(agent_dids=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuiteStoreActivateSuiteStoreOrderTokenActivatePostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[ActivateBody](algovoi_co_uk/models/activate_body.py) \| [ActivateBodyDict](algovoi_co_uk/models/activate_body.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [SuiteStoreActivateSuiteStoreOrderTokenActivatePostErrorBody](algovoi_co_uk/errors/suite_store_activate_suite_store_order_token_activate_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[SuiteStoreActivateSuiteStoreOrderTokenActivatePostErrorBody](algovoi_co_uk/errors/suite_store_activate_suite_store_order_token_activate_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def suite_store_checkout_suite_store_checkout_post(body: CheckoutBody | CheckoutBodyDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, SuiteStoreCheckoutSuiteStoreCheckoutPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a hosted-checkout payment link + a pending order keyed by the link token.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.suite_store.with_raw_response.suite_store_checkout_suite_store_checkout_post(
    CheckoutBody(package="some example string", email="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuiteStoreCheckoutSuiteStoreCheckoutPostErrorBody
```

**Async**

```python
result = await async_client.suite_store.with_raw_response.suite_store_checkout_suite_store_checkout_post(
    CheckoutBody(package="some example string", email="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuiteStoreCheckoutSuiteStoreCheckoutPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CheckoutBody](algovoi_co_uk/models/checkout_body.py) \| [CheckoutBodyDict](algovoi_co_uk/models/checkout_body.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [SuiteStoreCheckoutSuiteStoreCheckoutPostErrorBody](algovoi_co_uk/errors/suite_store_checkout_suite_store_checkout_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[SuiteStoreCheckoutSuiteStoreCheckoutPostErrorBody](algovoi_co_uk/errors/suite_store_checkout_suite_store_checkout_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def suite_store_order_status_suite_store_order_token_status_get(token: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, SuiteStoreOrderStatusSuiteStoreOrderTokenStatusGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.suite_store.with_raw_response.suite_store_order_status_suite_store_order_token_status_get(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuiteStoreOrderStatusSuiteStoreOrderTokenStatusGetErrorBody
```

**Async**

```python
result = await async_client.suite_store.with_raw_response.suite_store_order_status_suite_store_order_token_status_get(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuiteStoreOrderStatusSuiteStoreOrderTokenStatusGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [SuiteStoreOrderStatusSuiteStoreOrderTokenStatusGetErrorBody](algovoi_co_uk/errors/suite_store_order_status_suite_store_order_token_status_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[SuiteStoreOrderStatusSuiteStoreOrderTokenStatusGetErrorBody](algovoi_co_uk/errors/suite_store_order_status_suite_store_order_token_status_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def suite_store_settled_suite_store_settled_post(*, x_algovoi_signature: str | None = "", request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, SuiteStoreSettledSuiteStoreSettledPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Inbound settlement webhook. Verify HMAC → fulfil → cache + email. Idempotent.

Returns 200 once fulfilled (or already fulfilled / not-a-suite-order); 5xx on fulfilment failure
so the outbound dispatcher redelivers with backoff.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.suite_store.with_raw_response.suite_store_settled_suite_store_settled_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuiteStoreSettledSuiteStoreSettledPostErrorBody
```

**Async**

```python
result = await async_client.suite_store.with_raw_response.suite_store_settled_suite_store_settled_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuiteStoreSettledSuiteStoreSettledPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_algovoi_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>""</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [SuiteStoreSettledSuiteStoreSettledPostErrorBody](algovoi_co_uk/errors/suite_store_settled_suite_store_settled_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[SuiteStoreSettledSuiteStoreSettledPostErrorBody](algovoi_co_uk/errors/suite_store_settled_suite_store_settled_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## X402Protected

> Source: [X402Protected](algovoi_co_uk/apis/x402_protected.py)

<details>
<summary><code>def get_protected_resource_protected_resource_id_get(resource_id: str, *, tenant_id: UUID | None = None, x_payment: str | None = None, payment_signature: str | None = None, x_atb_credential: str | None = None, x_atb_zk_credential: str | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, GetProtectedResourceProtectedResourceIdGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

x402-compliant protected resource endpoint.

Accepts payment proof via either header (compatible with both specs):
- X-PAYMENT (gateway spec)
- PAYMENT-SIGNATURE (coinbase/x402 spec, used by AlgoVoi extension)

- No payment header → HTTP 402 + PAYMENT-REQUIRED header
- Payment header → verify on-chain → HTTP 200 + body

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.x402_protected.with_raw_response.get_protected_resource_protected_resource_id_get("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProtectedResourceProtectedResourceIdGetErrorBody
```

**Async**

```python
result = await async_client.x402_protected.with_raw_response.get_protected_resource_protected_resource_id_get(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProtectedResourceProtectedResourceIdGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_id</code> | <code>str</code> | Value sent with the request. |
| <code>tenant_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_payment</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>payment_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_atb_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_atb_zk_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_tenant_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>authorization</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](algovoi_co_uk/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](algovoi_co_uk/core/results.py)&#91;Any, [GetProtectedResourceProtectedResourceIdGetErrorBody](algovoi_co_uk/errors/get_protected_resource_protected_resource_id_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetProtectedResourceProtectedResourceIdGetErrorBody](algovoi_co_uk/errors/get_protected_resource_protected_resource_id_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[RawError](algovoi_co_uk/core/results.py)</code> |
| 422 | <code>[HttpValidationError](algovoi_co_uk/models/http_validation_error.py)</code> |
| anything unmapped | <code>[RawError](algovoi_co_uk/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

