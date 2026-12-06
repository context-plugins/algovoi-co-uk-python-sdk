<!-- Generated file — do not edit; regenerated with the SDK. -->

# Subscriptions — operations

Accessor: `client.subscriptions` · Source: `algovoi_co_uk/apis/subscriptions.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.subscriptions.cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post

- **Route**: `POST /v1/subscriptions/{subscription_id}/cancel`
- **Server**: `default`
- **Signature**: `def cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post(subscription_id: UUID, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, body: CancelSubscriptionBody | CancelSubscriptionBodyDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subscription_id`
- **Params**: `subscription_id` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `SubscriptionResponse`
- **Returns (raw)**: `ApiResult[SubscriptionResponse, CancelSubscriptionEndpointV1SubscriptionsSubscriptionIdCancelPostErrorBody]`
- **Error**: `CancelSubscriptionEndpointV1SubscriptionsSubscriptionIdCancelPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelSubscriptionBody` | `algovoi_co_uk/models/cancel_subscription_body.py` |
| `CancelSubscriptionBodyDict` | `algovoi_co_uk/models/cancel_subscription_body.py` |
| `SubscriptionResponse` | `algovoi_co_uk/models/subscription_response.py` |
| `CancelSubscriptionEndpointV1SubscriptionsSubscriptionIdCancelPostErrorBody` | `algovoi_co_uk/errors/cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.subscriptions.create_subscription_endpoint_v1_subscriptions_post

- **Route**: `POST /v1/subscriptions`
- **Server**: `default`
- **Signature**: `def create_subscription_endpoint_v1_subscriptions_post(body: SubscriptionCreate | SubscriptionCreateDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `SubscriptionResponse`
- **Returns (raw)**: `ApiResult[SubscriptionResponse, CreateSubscriptionEndpointV1SubscriptionsPostErrorBody]`
- **Error**: `CreateSubscriptionEndpointV1SubscriptionsPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionCreate` | `algovoi_co_uk/models/subscription_create.py` |
| `SubscriptionCreateDict` | `algovoi_co_uk/models/subscription_create.py` |
| `SubscriptionResponse` | `algovoi_co_uk/models/subscription_response.py` |
| `CreateSubscriptionEndpointV1SubscriptionsPostErrorBody` | `algovoi_co_uk/errors/create_subscription_endpoint_v1_subscriptions_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.subscriptions.get_subscription_endpoint_v1_subscriptions_subscription_id_get

- **Route**: `GET /v1/subscriptions/{subscription_id}`
- **Server**: `default`
- **Signature**: `def get_subscription_endpoint_v1_subscriptions_subscription_id_get(subscription_id: UUID, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subscription_id`
- **Params**: `subscription_id` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `SubscriptionResponse`
- **Returns (raw)**: `ApiResult[SubscriptionResponse, GetSubscriptionEndpointV1SubscriptionsSubscriptionIdGetErrorBody]`
- **Error**: `GetSubscriptionEndpointV1SubscriptionsSubscriptionIdGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionResponse` | `algovoi_co_uk/models/subscription_response.py` |
| `GetSubscriptionEndpointV1SubscriptionsSubscriptionIdGetErrorBody` | `algovoi_co_uk/errors/get_subscription_endpoint_v1_subscriptions_subscription_id_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.subscriptions.list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get

- **Route**: `GET /v1/subscriptions/{subscription_id}/invoices`
- **Server**: `default`
- **Signature**: `def list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get(subscription_id: UUID, *, limit: int | None = 50, offset: int | None = 0, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subscription_id`
- **Params**: `subscription_id` — path · `limit` — query · `offset` — query · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `list[SubscriptionInvoiceResponse]`
- **Returns (raw)**: `ApiResult[list[SubscriptionInvoiceResponse], ListSubscriptionInvoicesEndpointV1SubscriptionsSubscriptionIdInvoicesGetErrorBody]`
- **Error**: `ListSubscriptionInvoicesEndpointV1SubscriptionsSubscriptionIdInvoicesGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionInvoiceResponse` | `algovoi_co_uk/models/subscription_invoice_response.py` |
| `ListSubscriptionInvoicesEndpointV1SubscriptionsSubscriptionIdInvoicesGetErrorBody` | `algovoi_co_uk/errors/list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.subscriptions.list_subscriptions_endpoint_v1_subscriptions_get

- **Route**: `GET /v1/subscriptions`
- **Server**: `default`
- **Signature**: `def list_subscriptions_endpoint_v1_subscriptions_get(*, status: str | None = None, limit: int | None = 50, offset: int | None = 0, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query · `limit` — query · `offset` — query · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `list[SubscriptionResponse]`
- **Returns (raw)**: `ApiResult[list[SubscriptionResponse], ListSubscriptionsEndpointV1SubscriptionsGetErrorBody]`
- **Error**: `ListSubscriptionsEndpointV1SubscriptionsGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionResponse` | `algovoi_co_uk/models/subscription_response.py` |
| `ListSubscriptionsEndpointV1SubscriptionsGetErrorBody` | `algovoi_co_uk/errors/list_subscriptions_endpoint_v1_subscriptions_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.subscriptions.pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post

- **Route**: `POST /v1/subscriptions/{subscription_id}/pause`
- **Server**: `default`
- **Signature**: `def pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post(subscription_id: UUID, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subscription_id`
- **Params**: `subscription_id` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `SubscriptionResponse`
- **Returns (raw)**: `ApiResult[SubscriptionResponse, PauseSubscriptionEndpointV1SubscriptionsSubscriptionIdPausePostErrorBody]`
- **Error**: `PauseSubscriptionEndpointV1SubscriptionsSubscriptionIdPausePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionResponse` | `algovoi_co_uk/models/subscription_response.py` |
| `PauseSubscriptionEndpointV1SubscriptionsSubscriptionIdPausePostErrorBody` | `algovoi_co_uk/errors/pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.subscriptions.resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post

- **Route**: `POST /v1/subscriptions/{subscription_id}/resume`
- **Server**: `default`
- **Signature**: `def resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post(subscription_id: UUID, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subscription_id`
- **Params**: `subscription_id` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `SubscriptionResponse`
- **Returns (raw)**: `ApiResult[SubscriptionResponse, ResumeSubscriptionEndpointV1SubscriptionsSubscriptionIdResumePostErrorBody]`
- **Error**: `ResumeSubscriptionEndpointV1SubscriptionsSubscriptionIdResumePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionResponse` | `algovoi_co_uk/models/subscription_response.py` |
| `ResumeSubscriptionEndpointV1SubscriptionsSubscriptionIdResumePostErrorBody` | `algovoi_co_uk/errors/resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.subscriptions.update_subscription_endpoint_v1_subscriptions_subscription_id_patch

- **Route**: `PATCH /v1/subscriptions/{subscription_id}`
- **Server**: `default`
- **Signature**: `def update_subscription_endpoint_v1_subscriptions_subscription_id_patch(subscription_id: UUID, body: SubscriptionUpdate | SubscriptionUpdateDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subscription_id`, `body`
- **Params**: `subscription_id` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `SubscriptionResponse`
- **Returns (raw)**: `ApiResult[SubscriptionResponse, UpdateSubscriptionEndpointV1SubscriptionsSubscriptionIdPatchErrorBody]`
- **Error**: `UpdateSubscriptionEndpointV1SubscriptionsSubscriptionIdPatchErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionUpdate` | `algovoi_co_uk/models/subscription_update.py` |
| `SubscriptionUpdateDict` | `algovoi_co_uk/models/subscription_update.py` |
| `SubscriptionResponse` | `algovoi_co_uk/models/subscription_response.py` |
| `UpdateSubscriptionEndpointV1SubscriptionsSubscriptionIdPatchErrorBody` | `algovoi_co_uk/errors/update_subscription_endpoint_v1_subscriptions_subscription_id_patch_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

