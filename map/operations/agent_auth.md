<!-- Generated file — do not edit; regenerated with the SDK. -->

# AgentAuth — operations

Accessor: `client.agent_auth` · Source: `algovoi_co_uk/apis/agent_auth.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.agent_auth.exchange_atb_cert_auth_token_post

- **Route**: `POST /auth/token`
- **Server**: `default`
- **Signature**: `def exchange_atb_cert_auth_token_post(body: TokenRequest | TokenRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `TokenResponse`
- **Returns (raw)**: `ApiResult[TokenResponse, ExchangeAtbCertAuthTokenPostErrorBody]`
- **Error**: `ExchangeAtbCertAuthTokenPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TokenRequest` | `algovoi_co_uk/models/token_request.py` |
| `TokenRequestDict` | `algovoi_co_uk/models/token_request.py` |
| `TokenResponse` | `algovoi_co_uk/models/token_response.py` |
| `ExchangeAtbCertAuthTokenPostErrorBody` | `algovoi_co_uk/errors/exchange_atb_cert_auth_token_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.agent_auth.session_status_auth_token_status_get

- **Route**: `GET /auth/token/status`
- **Server**: `default`
- **Signature**: `def session_status_auth_token_status_get(*, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `authorization` — header
- **Returns (parsed)**: `SessionStatusResponse`
- **Returns (raw)**: `ApiResult[SessionStatusResponse, SessionStatusAuthTokenStatusGetErrorBody]`
- **Error**: `SessionStatusAuthTokenStatusGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SessionStatusResponse` | `algovoi_co_uk/models/session_status_response.py` |
| `SessionStatusAuthTokenStatusGetErrorBody` | `algovoi_co_uk/errors/session_status_auth_token_status_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

