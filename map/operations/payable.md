<!-- Generated file — do not edit; regenerated with the SDK. -->

# Payable — operations

Accessor: `client.payable` · Source: `algovoi_co_uk/apis/payable.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.payable.negotiate_capabilities_pay_v1_negotiate_get

- **Route**: `GET /pay/v1/negotiate`
- **Server**: `default`
- **Signature**: `def negotiate_capabilities_pay_v1_negotiate_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.payable.negotiate_pay_v1_negotiate_post

- **Route**: `POST /pay/v1/negotiate`
- **Server**: `default`
- **Signature**: `def negotiate_pay_v1_negotiate_post(body: NegotiateRequest | NegotiateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, NegotiatePayV1NegotiatePostErrorBody]`
- **Error**: `NegotiatePayV1NegotiatePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NegotiateRequest` | `algovoi_co_uk/models/negotiate_request.py` |
| `NegotiateRequestDict` | `algovoi_co_uk/models/negotiate_request.py` |
| `NegotiatePayV1NegotiatePostErrorBody` | `algovoi_co_uk/errors/negotiate_pay_v1_negotiate_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.payable.pay_compliance_receipt_pay_v1_compliance_receipt_post

- **Route**: `POST /pay/v1/compliance/receipt`
- **Server**: `default`
- **Signature**: `def pay_compliance_receipt_pay_v1_compliance_receipt_post(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.payable.pay_screen_url_pay_v1_screen_url_post

- **Route**: `POST /pay/v1/screen/url`
- **Server**: `default`
- **Signature**: `def pay_screen_url_pay_v1_screen_url_post(body: PayableUrlScreenRequest | PayableUrlScreenRequestDict, *, x_payment: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_payment` — header `x-payment` · `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, PayScreenUrlPayV1ScreenUrlPostErrorBody]`
- **Error**: `PayScreenUrlPayV1ScreenUrlPostErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [402] · `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PayableUrlScreenRequest` | `algovoi_co_uk/models/payable_url_screen_request.py` |
| `PayableUrlScreenRequestDict` | `algovoi_co_uk/models/payable_url_screen_request.py` |
| `PayScreenUrlPayV1ScreenUrlPostErrorBody` | `algovoi_co_uk/errors/pay_screen_url_pay_v1_screen_url_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.payable.pay_verify_receipt_pay_v1_verify_receipt_post

- **Route**: `POST /pay/v1/verify/receipt`
- **Server**: `default`
- **Signature**: `def pay_verify_receipt_pay_v1_verify_receipt_post(body: PayableReceiptVerifyRequest | PayableReceiptVerifyRequestDict, *, x_payment: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_payment` — header `x-payment` · `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, PayVerifyReceiptPayV1VerifyReceiptPostErrorBody]`
- **Error**: `PayVerifyReceiptPayV1VerifyReceiptPostErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [402] · `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PayableReceiptVerifyRequest` | `algovoi_co_uk/models/payable_receipt_verify_request.py` |
| `PayableReceiptVerifyRequestDict` | `algovoi_co_uk/models/payable_receipt_verify_request.py` |
| `PayVerifyReceiptPayV1VerifyReceiptPostErrorBody` | `algovoi_co_uk/errors/pay_verify_receipt_pay_v1_verify_receipt_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.payable.pay_verify_rfc9421_pay_v1_verify_rfc9421_post

- **Route**: `POST /pay/v1/verify/rfc9421`
- **Server**: `default`
- **Signature**: `def pay_verify_rfc9421_pay_v1_verify_rfc9421_post(body: PayableRfc9421VerifyRequest | PayableRfc9421VerifyRequestDict, *, x_payment: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_payment` — header `x-payment` · `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, PayVerifyRfc9421PayV1VerifyRfc9421PostErrorBody]`
- **Error**: `PayVerifyRfc9421PayV1VerifyRfc9421PostErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [402] · `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PayableRfc9421VerifyRequest` | `algovoi_co_uk/models/payable_rfc9421_verify_request.py` |
| `PayableRfc9421VerifyRequestDict` | `algovoi_co_uk/models/payable_rfc9421_verify_request.py` |
| `PayVerifyRfc9421PayV1VerifyRfc9421PostErrorBody` | `algovoi_co_uk/errors/pay_verify_rfc9421_pay_v1_verify_rfc9421_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.payable.payable_index_pay_v1_index_get

- **Route**: `GET /pay/v1/index`
- **Server**: `default`
- **Signature**: `def payable_index_pay_v1_index_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.payable.probe_compliance_pay_v1_compliance_receipt_get

- **Route**: `GET /pay/v1/compliance/receipt`
- **Server**: `default`
- **Signature**: `def probe_compliance_pay_v1_compliance_receipt_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.payable.probe_receipt_pay_v1_verify_receipt_get

- **Route**: `GET /pay/v1/verify/receipt`
- **Server**: `default`
- **Signature**: `def probe_receipt_pay_v1_verify_receipt_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.payable.probe_rfc9421_pay_v1_verify_rfc9421_get

- **Route**: `GET /pay/v1/verify/rfc9421`
- **Server**: `default`
- **Signature**: `def probe_rfc9421_pay_v1_verify_rfc9421_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.payable.probe_url_screen_pay_v1_screen_url_get

- **Route**: `GET /pay/v1/screen/url`
- **Server**: `default`
- **Signature**: `def probe_url_screen_pay_v1_screen_url_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

