<!-- Generated file — do not edit; regenerated with the SDK. -->

# PaymentLinks — operations

Accessor: `client.payment_links` · Source: `algovoi_co_uk/apis/payment_links.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.payment_links.create_dynamic_payment_link_v1_payment_links_post

- **Route**: `POST /v1/payment-links`
- **Server**: `default`
- **Signature**: `def create_dynamic_payment_link_v1_payment_links_post(body: DynamicPaymentLinkCreate | DynamicPaymentLinkCreateDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `DynamicPaymentLinkResponse`
- **Returns (raw)**: `ApiResult[DynamicPaymentLinkResponse, CreateDynamicPaymentLinkV1PaymentLinksPostErrorBody]`
- **Error**: `CreateDynamicPaymentLinkV1PaymentLinksPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DynamicPaymentLinkCreate` | `algovoi_co_uk/models/dynamic_payment_link_create.py` |
| `DynamicPaymentLinkCreateDict` | `algovoi_co_uk/models/dynamic_payment_link_create.py` |
| `DynamicPaymentLinkResponse` | `algovoi_co_uk/models/dynamic_payment_link_response.py` |
| `CreateDynamicPaymentLinkV1PaymentLinksPostErrorBody` | `algovoi_co_uk/errors/create_dynamic_payment_link_v1_payment_links_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

