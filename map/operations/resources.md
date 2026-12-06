<!-- Generated file — do not edit; regenerated with the SDK. -->

# Resources — operations

Accessor: `client.resources` · Source: `algovoi_co_uk/apis/resources.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.resources.get_resource_resources_resource_id_get

- **Route**: `GET /resources/{resource_id}`
- **Server**: `default`
- **Signature**: `def get_resource_resources_resource_id_get(resource_id: str, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_id`
- **Params**: `resource_id` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `ResourceResponse`
- **Returns (raw)**: `ApiResult[ResourceResponse, GetResourceResourcesResourceIdGetErrorBody]`
- **Error**: `GetResourceResourcesResourceIdGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceResponse` | `algovoi_co_uk/models/resource_response.py` |
| `GetResourceResourcesResourceIdGetErrorBody` | `algovoi_co_uk/errors/get_resource_resources_resource_id_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

