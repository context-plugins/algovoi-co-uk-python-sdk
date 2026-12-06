<!-- Generated file — do not edit; regenerated with the SDK. -->

# Payouts — operations

Accessor: `client.payouts` · Source: `algovoi_co_uk/apis/payouts.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.payouts.create_payout_v1_payouts_post

- **Route**: `POST /v1/payouts`
- **Server**: `default`
- **Signature**: `def create_payout_v1_payouts_post(body: PayoutCreate | PayoutCreateDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `PayoutCreateResponse`
- **Returns (raw)**: `ApiResult[PayoutCreateResponse, CreatePayoutV1PayoutsPostErrorBody]`
- **Error**: `CreatePayoutV1PayoutsPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PayoutCreate` | `algovoi_co_uk/models/payout_create.py` |
| `PayoutCreateDict` | `algovoi_co_uk/models/payout_create.py` |
| `PayoutCreateResponse` | `algovoi_co_uk/models/payout_create_response.py` |
| `CreatePayoutV1PayoutsPostErrorBody` | `algovoi_co_uk/errors/create_payout_v1_payouts_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

