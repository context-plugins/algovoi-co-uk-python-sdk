<!-- Generated file — do not edit; regenerated with the SDK. -->

# RecurringHostedAuth — operations

Accessor: `client.recurring_hosted_auth` · Source: `algovoi_co_uk/apis/recurring_hosted_auth.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.recurring_hosted_auth.confirm_token_v1_recurring_auth_token_confirm_post

- **Route**: `POST /v1/recurring/auth/{token}/confirm`
- **Server**: `default`
- **Signature**: `def confirm_token_v1_recurring_auth_token_confirm_post(token: str, body: HostedAuthConfirmRequest | HostedAuthConfirmRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`, `body`
- **Params**: `token` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `HostedAuthConfirmResponse`
- **Returns (raw)**: `ApiResult[HostedAuthConfirmResponse, ConfirmTokenV1RecurringAuthTokenConfirmPostErrorBody]`
- **Error**: `ConfirmTokenV1RecurringAuthTokenConfirmPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `HostedAuthConfirmRequest` | `algovoi_co_uk/models/hosted_auth_confirm_request.py` |
| `HostedAuthConfirmRequestDict` | `algovoi_co_uk/models/hosted_auth_confirm_request.py` |
| `HostedAuthConfirmResponse` | `algovoi_co_uk/models/hosted_auth_confirm_response.py` |
| `ConfirmTokenV1RecurringAuthTokenConfirmPostErrorBody` | `algovoi_co_uk/errors/confirm_token_v1_recurring_auth_token_confirm_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.recurring_hosted_auth.resolve_token_v1_recurring_auth_token_get

- **Route**: `GET /v1/recurring/auth/{token}`
- **Server**: `default`
- **Signature**: `def resolve_token_v1_recurring_auth_token_get(token: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`
- **Params**: `token` — path
- **Returns (parsed)**: `HostedAuthResolveResponse`
- **Returns (raw)**: `ApiResult[HostedAuthResolveResponse, ResolveTokenV1RecurringAuthTokenGetErrorBody]`
- **Error**: `ResolveTokenV1RecurringAuthTokenGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `HostedAuthResolveResponse` | `algovoi_co_uk/models/hosted_auth_resolve_response.py` |
| `ResolveTokenV1RecurringAuthTokenGetErrorBody` | `algovoi_co_uk/errors/resolve_token_v1_recurring_auth_token_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

