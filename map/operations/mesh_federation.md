<!-- Generated file — do not edit; regenerated with the SDK. -->

# MeshFederation — operations

Accessor: `client.mesh_federation` · Source: `algovoi_co_uk/apis/mesh_federation.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.mesh_federation.info_suite_store_mesh_fed_info_get

- **Route**: `GET /suite-store/mesh-fed/info`
- **Server**: `default`
- **Signature**: `def info_suite_store_mesh_fed_info_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.mesh_federation.provision_suite_store_mesh_fed_provision_post

- **Route**: `POST /suite-store/mesh-fed/provision`
- **Server**: `default`
- **Signature**: `def provision_suite_store_mesh_fed_provision_post(body: ProvisionRequest | ProvisionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ProvisionSuiteStoreMeshFedProvisionPostErrorBody]`
- **Error**: `ProvisionSuiteStoreMeshFedProvisionPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProvisionRequest` | `algovoi_co_uk/models/provision_request.py` |
| `ProvisionRequestDict` | `algovoi_co_uk/models/provision_request.py` |
| `ProvisionSuiteStoreMeshFedProvisionPostErrorBody` | `algovoi_co_uk/errors/provision_suite_store_mesh_fed_provision_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

