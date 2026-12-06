<!-- Generated file — do not edit; regenerated with the SDK. -->

# Recurring — operations

Accessor: `client.recurring` · Source: `algovoi_co_uk/apis/recurring.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.recurring.confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post

- **Route**: `POST /v1/recurring/authorities/{authority_id}/confirm`
- **Server**: `default`
- **Signature**: `def confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post(authority_id: UUID, body: AuthorityConfirmRequest | AuthorityConfirmRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authority_id`, `body`
- **Params**: `authority_id` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `AuthorityResponse`
- **Returns (raw)**: `ApiResult[AuthorityResponse, ConfirmAuthorityEndpointV1RecurringAuthoritiesAuthorityIdConfirmPostErrorBody]`
- **Error**: `ConfirmAuthorityEndpointV1RecurringAuthoritiesAuthorityIdConfirmPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthorityConfirmRequest` | `algovoi_co_uk/models/authority_confirm_request.py` |
| `AuthorityConfirmRequestDict` | `algovoi_co_uk/models/authority_confirm_request.py` |
| `AuthorityResponse` | `algovoi_co_uk/models/authority_response.py` |
| `ConfirmAuthorityEndpointV1RecurringAuthoritiesAuthorityIdConfirmPostErrorBody` | `algovoi_co_uk/errors/confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.recurring.create_authority_endpoint_v1_recurring_authorities_post

- **Route**: `POST /v1/recurring/authorities`
- **Server**: `default`
- **Signature**: `def create_authority_endpoint_v1_recurring_authorities_post(body: AuthorityCreate | AuthorityCreateDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `AuthorityCreateResponse`
- **Returns (raw)**: `ApiResult[AuthorityCreateResponse, CreateAuthorityEndpointV1RecurringAuthoritiesPostErrorBody]`
- **Error**: `CreateAuthorityEndpointV1RecurringAuthoritiesPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthorityCreate` | `algovoi_co_uk/models/authority_create.py` |
| `AuthorityCreateDict` | `algovoi_co_uk/models/authority_create.py` |
| `AuthorityCreateResponse` | `algovoi_co_uk/models/authority_create_response.py` |
| `CreateAuthorityEndpointV1RecurringAuthoritiesPostErrorBody` | `algovoi_co_uk/errors/create_authority_endpoint_v1_recurring_authorities_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.recurring.get_authority_endpoint_v1_recurring_authorities_authority_id_get

- **Route**: `GET /v1/recurring/authorities/{authority_id}`
- **Server**: `default`
- **Signature**: `def get_authority_endpoint_v1_recurring_authorities_authority_id_get(authority_id: UUID, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authority_id`
- **Params**: `authority_id` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `AuthorityResponse`
- **Returns (raw)**: `ApiResult[AuthorityResponse, GetAuthorityEndpointV1RecurringAuthoritiesAuthorityIdGetErrorBody]`
- **Error**: `GetAuthorityEndpointV1RecurringAuthoritiesAuthorityIdGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthorityResponse` | `algovoi_co_uk/models/authority_response.py` |
| `GetAuthorityEndpointV1RecurringAuthoritiesAuthorityIdGetErrorBody` | `algovoi_co_uk/errors/get_authority_endpoint_v1_recurring_authorities_authority_id_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.recurring.list_authorities_endpoint_v1_recurring_authorities_get

- **Route**: `GET /v1/recurring/authorities`
- **Server**: `default`
- **Signature**: `def list_authorities_endpoint_v1_recurring_authorities_get(*, subscription_id: UUID | None = None, status: str | None = None, limit: int | None = 50, offset: int | None = 0, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `subscription_id` — query · `status` — query · `limit` — query · `offset` — query · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `list[AuthorityResponse]`
- **Returns (raw)**: `ApiResult[list[AuthorityResponse], ListAuthoritiesEndpointV1RecurringAuthoritiesGetErrorBody]`
- **Error**: `ListAuthoritiesEndpointV1RecurringAuthoritiesGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthorityResponse` | `algovoi_co_uk/models/authority_response.py` |
| `ListAuthoritiesEndpointV1RecurringAuthoritiesGetErrorBody` | `algovoi_co_uk/errors/list_authorities_endpoint_v1_recurring_authorities_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.recurring.manual_pull_endpoint_v1_recurring_pulls_post

- **Route**: `POST /v1/recurring/pulls`
- **Server**: `default`
- **Signature**: `def manual_pull_endpoint_v1_recurring_pulls_post(body: PullCreate | PullCreateDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `AuthorityResponse`
- **Returns (raw)**: `ApiResult[AuthorityResponse, ManualPullEndpointV1RecurringPullsPostErrorBody]`
- **Error**: `ManualPullEndpointV1RecurringPullsPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PullCreate` | `algovoi_co_uk/models/pull_create.py` |
| `PullCreateDict` | `algovoi_co_uk/models/pull_create.py` |
| `AuthorityResponse` | `algovoi_co_uk/models/authority_response.py` |
| `ManualPullEndpointV1RecurringPullsPostErrorBody` | `algovoi_co_uk/errors/manual_pull_endpoint_v1_recurring_pulls_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.recurring.pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post

- **Route**: `POST /v1/recurring/authorities/{authority_id}/pause`
- **Server**: `default`
- **Signature**: `def pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post(authority_id: UUID, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authority_id`
- **Params**: `authority_id` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `AuthorityResponse`
- **Returns (raw)**: `ApiResult[AuthorityResponse, PauseAuthorityEndpointV1RecurringAuthoritiesAuthorityIdPausePostErrorBody]`
- **Error**: `PauseAuthorityEndpointV1RecurringAuthoritiesAuthorityIdPausePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthorityResponse` | `algovoi_co_uk/models/authority_response.py` |
| `PauseAuthorityEndpointV1RecurringAuthoritiesAuthorityIdPausePostErrorBody` | `algovoi_co_uk/errors/pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.recurring.resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post

- **Route**: `POST /v1/recurring/authorities/{authority_id}/resume`
- **Server**: `default`
- **Signature**: `def resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post(authority_id: UUID, body: AuthorityResumeRequest | AuthorityResumeRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authority_id`, `body`
- **Params**: `authority_id` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `AuthorityResponse`
- **Returns (raw)**: `ApiResult[AuthorityResponse, ResumeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdResumePostErrorBody]`
- **Error**: `ResumeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdResumePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthorityResumeRequest` | `algovoi_co_uk/models/authority_resume_request.py` |
| `AuthorityResumeRequestDict` | `algovoi_co_uk/models/authority_resume_request.py` |
| `AuthorityResponse` | `algovoi_co_uk/models/authority_response.py` |
| `ResumeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdResumePostErrorBody` | `algovoi_co_uk/errors/resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.recurring.revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post

- **Route**: `POST /v1/recurring/authorities/{authority_id}/revoke`
- **Server**: `default`
- **Signature**: `def revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post(authority_id: UUID, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authority_id`
- **Params**: `authority_id` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `AuthorityResponse`
- **Returns (raw)**: `ApiResult[AuthorityResponse, RevokeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdRevokePostErrorBody]`
- **Error**: `RevokeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdRevokePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthorityResponse` | `algovoi_co_uk/models/authority_response.py` |
| `RevokeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdRevokePostErrorBody` | `algovoi_co_uk/errors/revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

