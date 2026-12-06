<!-- Generated file — do not edit; regenerated with the SDK. -->

# X402Protected — operations

Accessor: `client.x402_protected` · Source: `algovoi_co_uk/apis/x402_protected.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.x402_protected.get_protected_resource_protected_resource_id_get

- **Route**: `GET /protected/{resource_id}`
- **Server**: `default`
- **Signature**: `def get_protected_resource_protected_resource_id_get(resource_id: str, *, tenant_id: UUID | None = None, x_payment: str | None = None, payment_signature: str | None = None, x_atb_credential: str | None = None, x_atb_zk_credential: str | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_id`
- **Params**: `resource_id` — path · `tenant_id` — query · `x_payment` — header `x-payment` · `payment_signature` — header `PAYMENT-SIGNATURE` · `x_atb_credential` — header `X-ATB-Credential` · `x_atb_zk_credential` — header `X-ATB-ZK-Credential` · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, GetProtectedResourceProtectedResourceIdGetErrorBody]`
- **Error**: `GetProtectedResourceProtectedResourceIdGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [402, anything unmapped]

| Type | Source |
| --- | --- |
| `GetProtectedResourceProtectedResourceIdGetErrorBody` | `algovoi_co_uk/errors/get_protected_resource_protected_resource_id_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

