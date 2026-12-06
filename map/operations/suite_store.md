<!-- Generated file — do not edit; regenerated with the SDK. -->

# SuiteStore — operations

Accessor: `client.suite_store` · Source: `algovoi_co_uk/apis/suite_store.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.suite_store.suite_store_activate_suite_store_order_token_activate_post

- **Route**: `POST /suite-store/order/{token}/activate`
- **Server**: `default`
- **Signature**: `def suite_store_activate_suite_store_order_token_activate_post(token: str, body: ActivateBody | ActivateBodyDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`, `body`
- **Params**: `token` — path · `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, SuiteStoreActivateSuiteStoreOrderTokenActivatePostErrorBody]`
- **Error**: `SuiteStoreActivateSuiteStoreOrderTokenActivatePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ActivateBody` | `algovoi_co_uk/models/activate_body.py` |
| `ActivateBodyDict` | `algovoi_co_uk/models/activate_body.py` |
| `SuiteStoreActivateSuiteStoreOrderTokenActivatePostErrorBody` | `algovoi_co_uk/errors/suite_store_activate_suite_store_order_token_activate_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.suite_store.suite_store_checkout_suite_store_checkout_post

- **Route**: `POST /suite-store/checkout`
- **Server**: `default`
- **Signature**: `def suite_store_checkout_suite_store_checkout_post(body: CheckoutBody | CheckoutBodyDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, SuiteStoreCheckoutSuiteStoreCheckoutPostErrorBody]`
- **Error**: `SuiteStoreCheckoutSuiteStoreCheckoutPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CheckoutBody` | `algovoi_co_uk/models/checkout_body.py` |
| `CheckoutBodyDict` | `algovoi_co_uk/models/checkout_body.py` |
| `SuiteStoreCheckoutSuiteStoreCheckoutPostErrorBody` | `algovoi_co_uk/errors/suite_store_checkout_suite_store_checkout_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.suite_store.suite_store_order_status_suite_store_order_token_status_get

- **Route**: `GET /suite-store/order/{token}/status`
- **Server**: `default`
- **Signature**: `def suite_store_order_status_suite_store_order_token_status_get(token: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`
- **Params**: `token` — path
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, SuiteStoreOrderStatusSuiteStoreOrderTokenStatusGetErrorBody]`
- **Error**: `SuiteStoreOrderStatusSuiteStoreOrderTokenStatusGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuiteStoreOrderStatusSuiteStoreOrderTokenStatusGetErrorBody` | `algovoi_co_uk/errors/suite_store_order_status_suite_store_order_token_status_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.suite_store.suite_store_settled_suite_store_settled_post

- **Route**: `POST /suite-store/settled`
- **Server**: `default`
- **Signature**: `def suite_store_settled_suite_store_settled_post(*, x_algovoi_signature: str | None = "", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_algovoi_signature` — header `x-algovoi-signature`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, SuiteStoreSettledSuiteStoreSettledPostErrorBody]`
- **Error**: `SuiteStoreSettledSuiteStoreSettledPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuiteStoreSettledSuiteStoreSettledPostErrorBody` | `algovoi_co_uk/errors/suite_store_settled_suite_store_settled_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

