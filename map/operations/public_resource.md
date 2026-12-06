<!-- Generated file — do not edit; regenerated with the SDK. -->

# PublicResource — operations

Accessor: `client.public_resource` · Source: `algovoi_co_uk/apis/public_resource.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.public_resource.public_resource_r_tenant_short_id_resource_id_get

- **Route**: `GET /r/{tenant_short_id}/{resource_id}`
- **Server**: `default`
- **Signature**: `def public_resource_r_tenant_short_id_resource_id_get(tenant_short_id: str, resource_id: str, *, x_payment: str | None = None, payment_signature: str | None = None, x_atb_credential: str | None = None, x_atb_zk_credential: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tenant_short_id`, `resource_id`
- **Params**: `tenant_short_id` — path · `resource_id` — path · `x_payment` — header `X-PAYMENT` · `payment_signature` — header `PAYMENT-SIGNATURE` · `x_atb_credential` — header `X-ATB-Credential` · `x_atb_zk_credential` — header `X-ATB-ZK-Credential`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, PublicResourceRTenantShortIdResourceIdGetErrorBody]`
- **Error**: `PublicResourceRTenantShortIdResourceIdGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [402, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `PublicResourceRTenantShortIdResourceIdGetErrorBody` | `algovoi_co_uk/errors/public_resource_r_tenant_short_id_resource_id_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

