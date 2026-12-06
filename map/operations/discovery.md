<!-- Generated file — do not edit; regenerated with the SDK. -->

# Discovery — operations

Accessor: `client.discovery` · Source: `algovoi_co_uk/apis/discovery.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.discovery.list_resources

- **Route**: `GET /discovery/resources`
- **Server**: `default_algo_voi_agent_trust_bench_discovery_api`
- **Signature**: `def list_resources(*, origin: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `origin` — query
- **Returns (parsed)**: `DiscoveryResourcesResponse`
- **Returns (raw)**: `ApiResult[DiscoveryResourcesResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DiscoveryResourcesResponse` | `algovoi_co_uk/models/discovery_resources_response.py` |

### client.discovery.well_known_x402

- **Route**: `GET /.well-known/x402.json`
- **Server**: `default_algo_voi_agent_trust_bench_discovery_api`
- **Signature**: `def well_known_x402(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

