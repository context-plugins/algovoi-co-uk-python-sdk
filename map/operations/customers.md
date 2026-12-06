<!-- Generated file — do not edit; regenerated with the SDK. -->

# Customers — operations

Accessor: `client.customers` · Source: `algovoi_co_uk/apis/customers.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.customers.create_customer_endpoint_v1_customers_post

- **Route**: `POST /v1/customers`
- **Server**: `default`
- **Signature**: `def create_customer_endpoint_v1_customers_post(body: CustomerCreate | CustomerCreateDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `CustomerResponse`
- **Returns (raw)**: `ApiResult[CustomerResponse, CreateCustomerEndpointV1CustomersPostErrorBody]`
- **Error**: `CreateCustomerEndpointV1CustomersPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomerCreate` | `algovoi_co_uk/models/customer_create.py` |
| `CustomerCreateDict` | `algovoi_co_uk/models/customer_create.py` |
| `CustomerResponse` | `algovoi_co_uk/models/customer_response.py` |
| `CreateCustomerEndpointV1CustomersPostErrorBody` | `algovoi_co_uk/errors/create_customer_endpoint_v1_customers_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.customers.list_customers_endpoint_v1_customers_get

- **Route**: `GET /v1/customers`
- **Server**: `default`
- **Signature**: `def list_customers_endpoint_v1_customers_get(*, limit: int | None = 50, offset: int | None = 0, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `offset` — query · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `list[CustomerResponse]`
- **Returns (raw)**: `ApiResult[list[CustomerResponse], ListCustomersEndpointV1CustomersGetErrorBody]`
- **Error**: `ListCustomersEndpointV1CustomersGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomerResponse` | `algovoi_co_uk/models/customer_response.py` |
| `ListCustomersEndpointV1CustomersGetErrorBody` | `algovoi_co_uk/errors/list_customers_endpoint_v1_customers_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

