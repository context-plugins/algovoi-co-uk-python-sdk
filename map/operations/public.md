<!-- Generated file — do not edit; regenerated with the SDK. -->

# Public — operations

Accessor: `client.public` · Source: `algovoi_co_uk/apis/public.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.public.public_cancel_commit_subscription_cancel_secret_cancel_post

- **Route**: `POST /subscription/{cancel_secret}/cancel`
- **Server**: `default`
- **Signature**: `def public_cancel_commit_subscription_cancel_secret_cancel_post(cancel_secret: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cancel_secret`
- **Params**: `cancel_secret` — path
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, PublicCancelCommitSubscriptionCancelSecretCancelPostErrorBody]`
- **Error**: `PublicCancelCommitSubscriptionCancelSecretCancelPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PublicCancelCommitSubscriptionCancelSecretCancelPostErrorBody` | `algovoi_co_uk/errors/public_cancel_commit_subscription_cancel_secret_cancel_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.public.public_cancel_page_subscription_cancel_secret_cancel_get

- **Route**: `GET /subscription/{cancel_secret}/cancel`
- **Server**: `default`
- **Signature**: `def public_cancel_page_subscription_cancel_secret_cancel_get(cancel_secret: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cancel_secret`
- **Params**: `cancel_secret` — path
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, PublicCancelPageSubscriptionCancelSecretCancelGetErrorBody]`
- **Error**: `PublicCancelPageSubscriptionCancelSecretCancelGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PublicCancelPageSubscriptionCancelSecretCancelGetErrorBody` | `algovoi_co_uk/errors/public_cancel_page_subscription_cancel_secret_cancel_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

