<!-- Generated file — do not edit; regenerated with the SDK. -->

# Signup — operations

Accessor: `client.signup` · Source: `algovoi_co_uk/apis/signup.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.signup.cloud_signup_proxy_cloud_signup_create_post

- **Route**: `POST /cloud-signup/create`
- **Server**: `default`
- **Signature**: `def cloud_signup_proxy_cloud_signup_create_post(body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, CloudSignupProxyCloudSignupCreatePostErrorBody]`
- **Error**: `CloudSignupProxyCloudSignupCreatePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CloudSignupProxyCloudSignupCreatePostErrorBody` | `algovoi_co_uk/errors/cloud_signup_proxy_cloud_signup_create_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.signup.signup_proxy_signup_create_post

- **Route**: `POST /signup/create`
- **Server**: `default`
- **Signature**: `def signup_proxy_signup_create_post(body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, SignupProxySignupCreatePostErrorBody]`
- **Error**: `SignupProxySignupCreatePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SignupProxySignupCreatePostErrorBody` | `algovoi_co_uk/errors/signup_proxy_signup_create_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

