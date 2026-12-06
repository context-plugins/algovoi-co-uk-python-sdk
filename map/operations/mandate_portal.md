<!-- Generated file — do not edit; regenerated with the SDK. -->

# MandatePortal — operations

Accessor: `client.mandate_portal` · Source: `algovoi_co_uk/apis/mandate_portal.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.mandate_portal.get_mandate_portal_mandate_portal_mandate_id_get

- **Route**: `GET /mandate/portal/{mandate_id}`
- **Server**: `default`
- **Signature**: `def get_mandate_portal_mandate_portal_mandate_id_get(mandate_id: UUID, *, include_token: bool | None = True, tenant_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `mandate_id`
- **Params**: `mandate_id` — path · `include_token` — query · `tenant_id` — query
- **Returns (parsed)**: `MandatePortalResponse`
- **Returns (raw)**: `ApiResult[MandatePortalResponse, GetMandatePortalMandatePortalMandateIdGetErrorBody]`
- **Error**: `GetMandatePortalMandatePortalMandateIdGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MandatePortalResponse` | `algovoi_co_uk/models/mandate_portal_response.py` |
| `GetMandatePortalMandatePortalMandateIdGetErrorBody` | `algovoi_co_uk/errors/get_mandate_portal_mandate_portal_mandate_id_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.mandate_portal.portal_topup_capture_mandate_portal_mandate_id_topup_capture_post

- **Route**: `POST /mandate/portal/{mandate_id}/topup/capture`
- **Server**: `default`
- **Signature**: `def portal_topup_capture_mandate_portal_mandate_id_topup_capture_post(mandate_id: UUID, token: str, *, tenant_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `mandate_id`, `token`
- **Params**: `mandate_id` — path · `token` — query · `tenant_id` — query
- **Returns (parsed)**: `TopupCaptureResponse`
- **Returns (raw)**: `ApiResult[TopupCaptureResponse, PortalTopupCaptureMandatePortalMandateIdTopupCapturePostErrorBody]`
- **Error**: `PortalTopupCaptureMandatePortalMandateIdTopupCapturePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TopupCaptureResponse` | `algovoi_co_uk/models/topup_capture_response.py` |
| `PortalTopupCaptureMandatePortalMandateIdTopupCapturePostErrorBody` | `algovoi_co_uk/errors/portal_topup_capture_mandate_portal_mandate_id_topup_capture_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.mandate_portal.portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post

- **Route**: `POST /mandate/portal/{mandate_id}/topup/initiate`
- **Server**: `default`
- **Signature**: `def portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post(mandate_id: UUID, body: TopupInitiateRequest | TopupInitiateRequestDict, *, tenant_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `mandate_id`, `body`
- **Params**: `mandate_id` — path · `tenant_id` — query · `body` — JSON body
- **Returns (parsed)**: `TopupInitiateResponse`
- **Returns (raw)**: `ApiResult[TopupInitiateResponse, PortalTopupInitiateMandatePortalMandateIdTopupInitiatePostErrorBody]`
- **Error**: `PortalTopupInitiateMandatePortalMandateIdTopupInitiatePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TopupInitiateRequest` | `algovoi_co_uk/models/topup_initiate_request.py` |
| `TopupInitiateRequestDict` | `algovoi_co_uk/models/topup_initiate_request.py` |
| `TopupInitiateResponse` | `algovoi_co_uk/models/topup_initiate_response.py` |
| `PortalTopupInitiateMandatePortalMandateIdTopupInitiatePostErrorBody` | `algovoi_co_uk/errors/portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

