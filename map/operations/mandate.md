<!-- Generated file — do not edit; regenerated with the SDK. -->

# Mandate — operations

Accessor: `client.mandate` · Source: `algovoi_co_uk/apis/mandate.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.mandate.mandate_pay_mandate_pay_post

- **Route**: `POST /mandate/pay`
- **Server**: `default`
- **Signature**: `def mandate_pay_mandate_pay_post(body: MandatePayRequest | MandatePayRequestDict, *, tenant_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `tenant_id` — query · `body` — JSON body
- **Returns (parsed)**: `MandatePayResponse`
- **Returns (raw)**: `ApiResult[MandatePayResponse, MandatePayMandatePayPostErrorBody]`
- **Error**: `MandatePayMandatePayPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MandatePayRequest` | `algovoi_co_uk/models/mandate_pay_request.py` |
| `MandatePayRequestDict` | `algovoi_co_uk/models/mandate_pay_request.py` |
| `MandatePayResponse` | `algovoi_co_uk/models/mandate_pay_response.py` |
| `MandatePayMandatePayPostErrorBody` | `algovoi_co_uk/errors/mandate_pay_mandate_pay_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

