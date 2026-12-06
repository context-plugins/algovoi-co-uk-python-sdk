<!-- Generated file — do not edit; regenerated with the SDK. -->

# PayableIdentity — operations

Accessor: `client.payable_identity` · Source: `algovoi_co_uk/apis/payable_identity.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.payable_identity.verify_receipt_post_v1_receipt_verify_post

- **Route**: `POST /v1/receipt/verify`
- **Server**: `default`
- **Signature**: `def verify_receipt_post_v1_receipt_verify_post(body: ReceiptVerifyRequest | ReceiptVerifyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApi`
- **Returns (raw)**: `ApiResult[ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApi, VerifyReceiptPostV1ReceiptVerifyPostErrorBody]`
- **Error**: `VerifyReceiptPostV1ReceiptVerifyPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReceiptVerifyRequest` | `algovoi_co_uk/models/receipt_verify_request.py` |
| `ReceiptVerifyRequestDict` | `algovoi_co_uk/models/receipt_verify_request.py` |
| `ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApi` | `algovoi_co_uk/models/receipt_verify_response_algo_voi_payable_core_payable_identity_api.py` |
| `VerifyReceiptPostV1ReceiptVerifyPostErrorBody` | `algovoi_co_uk/errors/verify_receipt_post_v1_receipt_verify_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

