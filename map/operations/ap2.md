<!-- Generated file — do not edit; regenerated with the SDK. -->

# Ap2 — operations

Accessor: `client.ap2` · Source: `algovoi_co_uk/apis/ap2.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ap2.ap2_verify_v1_ap2_verify_post

- **Route**: `POST /v1/ap2/verify`
- **Server**: `default`
- **Signature**: `def ap2_verify_v1_ap2_verify_post(body: Ap2VerifyRequest | Ap2VerifyRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `Ap2VerifyResponse`
- **Returns (raw)**: `ApiResult[Ap2VerifyResponse, Ap2VerifyV1Ap2VerifyPostErrorBody]`
- **Error**: `Ap2VerifyV1Ap2VerifyPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Ap2VerifyRequest` | `algovoi_co_uk/models/ap2_verify_request.py` |
| `Ap2VerifyRequestDict` | `algovoi_co_uk/models/ap2_verify_request.py` |
| `Ap2VerifyResponse` | `algovoi_co_uk/models/ap2_verify_response.py` |
| `Ap2VerifyV1Ap2VerifyPostErrorBody` | `algovoi_co_uk/errors/ap2_verify_v1_ap2_verify_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.ap2.confirm_payment_ap2_confirm_post

- **Route**: `POST /ap2/confirm`
- **Server**: `default`
- **Signature**: `def confirm_payment_ap2_confirm_post(body: Ap2ConfirmRequest | Ap2ConfirmRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `Ap2ConfirmResponse`
- **Returns (raw)**: `ApiResult[Ap2ConfirmResponse, ConfirmPaymentAp2ConfirmPostErrorBody]`
- **Error**: `ConfirmPaymentAp2ConfirmPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Ap2ConfirmRequest` | `algovoi_co_uk/models/ap2_confirm_request.py` |
| `Ap2ConfirmRequestDict` | `algovoi_co_uk/models/ap2_confirm_request.py` |
| `Ap2ConfirmResponse` | `algovoi_co_uk/models/ap2_confirm_response.py` |
| `ConfirmPaymentAp2ConfirmPostErrorBody` | `algovoi_co_uk/errors/confirm_payment_ap2_confirm_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.ap2.get_status_ap2_status_cart_id_get

- **Route**: `GET /ap2/status/{cart_id}`
- **Server**: `default`
- **Signature**: `def get_status_ap2_status_cart_id_get(cart_id: str, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cart_id`
- **Params**: `cart_id` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `Ap2StatusResponse`
- **Returns (raw)**: `ApiResult[Ap2StatusResponse, GetStatusAp2StatusCartIdGetErrorBody]`
- **Error**: `GetStatusAp2StatusCartIdGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Ap2StatusResponse` | `algovoi_co_uk/models/ap2_status_response.py` |
| `GetStatusAp2StatusCartIdGetErrorBody` | `algovoi_co_uk/errors/get_status_ap2_status_cart_id_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.ap2.initiate_payment_ap2_pay_post

- **Route**: `POST /ap2/pay`
- **Server**: `default`
- **Signature**: `def initiate_payment_ap2_pay_post(body: Ap2PayRequest | Ap2PayRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `Ap2PayResponse`
- **Returns (raw)**: `ApiResult[Ap2PayResponse, InitiatePaymentAp2PayPostErrorBody]`
- **Error**: `InitiatePaymentAp2PayPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Ap2PayRequest` | `algovoi_co_uk/models/ap2_pay_request.py` |
| `Ap2PayRequestDict` | `algovoi_co_uk/models/ap2_pay_request.py` |
| `Ap2PayResponse` | `algovoi_co_uk/models/ap2_pay_response.py` |
| `InitiatePaymentAp2PayPostErrorBody` | `algovoi_co_uk/errors/initiate_payment_ap2_pay_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.ap2.list_extensions_ap2_extensions_get

- **Route**: `GET /ap2/extensions`
- **Server**: `default`
- **Signature**: `def list_extensions_ap2_extensions_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Ap2ExtensionsResponse`
- **Returns (raw)**: `ApiResult[Ap2ExtensionsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Ap2ExtensionsResponse` | `algovoi_co_uk/models/ap2_extensions_response.py` |

### client.ap2.submit_cart_ap2_cart_post

- **Route**: `POST /ap2/cart`
- **Server**: `default`
- **Signature**: `def submit_cart_ap2_cart_post(body: Ap2CartRequest | Ap2CartRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `Ap2CartResponse`
- **Returns (raw)**: `ApiResult[Ap2CartResponse, SubmitCartAp2CartPostErrorBody]`
- **Error**: `SubmitCartAp2CartPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Ap2CartRequest` | `algovoi_co_uk/models/ap2_cart_request.py` |
| `Ap2CartRequestDict` | `algovoi_co_uk/models/ap2_cart_request.py` |
| `Ap2CartResponse` | `algovoi_co_uk/models/ap2_cart_response.py` |
| `SubmitCartAp2CartPostErrorBody` | `algovoi_co_uk/errors/submit_cart_ap2_cart_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.ap2.submit_intent_ap2_intent_post

- **Route**: `POST /ap2/intent`
- **Server**: `default`
- **Signature**: `def submit_intent_ap2_intent_post(body: Ap2IntentRequest | Ap2IntentRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `Ap2IntentResponse`
- **Returns (raw)**: `ApiResult[Ap2IntentResponse, SubmitIntentAp2IntentPostErrorBody]`
- **Error**: `SubmitIntentAp2IntentPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Ap2IntentRequest` | `algovoi_co_uk/models/ap2_intent_request.py` |
| `Ap2IntentRequestDict` | `algovoi_co_uk/models/ap2_intent_request.py` |
| `Ap2IntentResponse` | `algovoi_co_uk/models/ap2_intent_response.py` |
| `SubmitIntentAp2IntentPostErrorBody` | `algovoi_co_uk/errors/submit_intent_ap2_intent_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

