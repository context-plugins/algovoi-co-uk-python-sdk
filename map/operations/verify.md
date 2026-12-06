<!-- Generated file — do not edit; regenerated with the SDK. -->

# Verify — operations

Accessor: `client.verify` · Source: `algovoi_co_uk/apis/verify.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.verify.action_ref_info_verify_action_ref_get

- **Route**: `GET /verify/action-ref`
- **Server**: `default`
- **Signature**: `def action_ref_info_verify_action_ref_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.verify.explain_verify_rfc9421_explain_post

- **Route**: `POST /verify/rfc9421/explain`
- **Server**: `default`
- **Signature**: `def explain_verify_rfc9421_explain_post(body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ExplainVerifyRfc9421ExplainPostErrorBody]`
- **Error**: `ExplainVerifyRfc9421ExplainPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExplainVerifyRfc9421ExplainPostErrorBody` | `algovoi_co_uk/errors/explain_verify_rfc9421_explain_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.verify.mpp_verify_v1_verify_post

- **Route**: `POST /v1/verify`
- **Server**: `default`
- **Signature**: `def mpp_verify_v1_verify_post(body: MppVerifyRequest | MppVerifyRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `MppVerifyResponse`
- **Returns (raw)**: `ApiResult[MppVerifyResponse, MppVerifyV1VerifyPostErrorBody]`
- **Error**: `MppVerifyV1VerifyPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MppVerifyRequest` | `algovoi_co_uk/models/mpp_verify_request.py` |
| `MppVerifyRequestDict` | `algovoi_co_uk/models/mpp_verify_request.py` |
| `MppVerifyResponse` | `algovoi_co_uk/models/mpp_verify_response.py` |
| `MppVerifyV1VerifyPostErrorBody` | `algovoi_co_uk/errors/mpp_verify_v1_verify_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.verify.rfc9421_info_verify_rfc9421_get

- **Route**: `GET /verify/rfc9421`
- **Server**: `default`
- **Signature**: `def rfc9421_info_verify_rfc9421_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.verify.sign_demo_verify_rfc9421_sign_post

- **Route**: `POST /verify/rfc9421/sign`
- **Server**: `default`
- **Signature**: `def sign_demo_verify_rfc9421_sign_post(body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SignDemoVerifyRfc9421SignPostErrorBody]`
- **Error**: `SignDemoVerifyRfc9421SignPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SignDemoVerifyRfc9421SignPostErrorBody` | `algovoi_co_uk/errors/sign_demo_verify_rfc9421_sign_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.verify.verify_action_ref_verify_action_ref_post

- **Route**: `POST /verify/action-ref`
- **Server**: `default`
- **Signature**: `def verify_action_ref_verify_action_ref_post(body: ActionRefRequest | ActionRefRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ActionRefResponse`
- **Returns (raw)**: `ApiResult[ActionRefResponse, VerifyActionRefVerifyActionRefPostErrorBody]`
- **Error**: `VerifyActionRefVerifyActionRefPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRefRequest` | `algovoi_co_uk/models/action_ref_request.py` |
| `ActionRefRequestDict` | `algovoi_co_uk/models/action_ref_request.py` |
| `ActionRefResponse` | `algovoi_co_uk/models/action_ref_response.py` |
| `VerifyActionRefVerifyActionRefPostErrorBody` | `algovoi_co_uk/errors/verify_action_ref_verify_action_ref_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.verify.verify_verify_post

- **Route**: `POST /verify`
- **Server**: `default`
- **Signature**: `def verify_verify_post(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.verify.verify_verify_rfc9421_post

- **Route**: `POST /verify/rfc9421`
- **Server**: `default`
- **Signature**: `def verify_verify_rfc9421_post(body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], VerifyVerifyRfc9421PostErrorBody]`
- **Error**: `VerifyVerifyRfc9421PostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VerifyVerifyRfc9421PostErrorBody` | `algovoi_co_uk/errors/verify_verify_rfc9421_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

