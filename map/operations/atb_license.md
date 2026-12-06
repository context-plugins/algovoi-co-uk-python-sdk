<!-- Generated file — do not edit; regenerated with the SDK. -->

# AtbLicense — operations

Accessor: `client.atb_license` · Source: `algovoi_co_uk/apis/atb_license.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.atb_license.activate_atb_license_activate_post

- **Route**: `POST /atb/license/activate`
- **Server**: `default`
- **Signature**: `def activate_atb_license_activate_post(body: ActivateRequest | ActivateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ActivateResponse`
- **Returns (raw)**: `ApiResult[ActivateResponse, ActivateAtbLicenseActivatePostErrorBody]`
- **Error**: `ActivateAtbLicenseActivatePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ActivateRequest` | `algovoi_co_uk/models/activate_request.py` |
| `ActivateRequestDict` | `algovoi_co_uk/models/activate_request.py` |
| `ActivateResponse` | `algovoi_co_uk/models/activate_response.py` |
| `ActivateAtbLicenseActivatePostErrorBody` | `algovoi_co_uk/errors/activate_atb_license_activate_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

