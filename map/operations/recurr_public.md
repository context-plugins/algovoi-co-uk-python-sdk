<!-- Generated file — do not edit; regenerated with the SDK. -->

# RecurrPublic — operations

Accessor: `client.recurr_public` · Source: `algovoi_co_uk/apis/recurr_public.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.recurr_public.portal_page_recurr_portal_get

- **Route**: `GET /recurr/portal`
- **Server**: `default`
- **Signature**: `def portal_page_recurr_portal_get(*, chain: str | None = "base_mainnet", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `chain` — query
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, PortalPageRecurrPortalGetErrorBody]`
- **Error**: `PortalPageRecurrPortalGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PortalPageRecurrPortalGetErrorBody` | `algovoi_co_uk/errors/portal_page_recurr_portal_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.recurr_public.public_cancel_commit_recurr_cancel_cancel_secret_post

- **Route**: `POST /recurr/cancel/{cancel_secret}`
- **Server**: `default`
- **Signature**: `def public_cancel_commit_recurr_cancel_cancel_secret_post(cancel_secret: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cancel_secret`
- **Params**: `cancel_secret` — path
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, PublicCancelCommitRecurrCancelCancelSecretPostErrorBody]`
- **Error**: `PublicCancelCommitRecurrCancelCancelSecretPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PublicCancelCommitRecurrCancelCancelSecretPostErrorBody` | `algovoi_co_uk/errors/public_cancel_commit_recurr_cancel_cancel_secret_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.recurr_public.public_cancel_page_recurr_cancel_cancel_secret_get

- **Route**: `GET /recurr/cancel/{cancel_secret}`
- **Server**: `default`
- **Signature**: `def public_cancel_page_recurr_cancel_cancel_secret_get(cancel_secret: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cancel_secret`
- **Params**: `cancel_secret` — path
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, PublicCancelPageRecurrCancelCancelSecretGetErrorBody]`
- **Error**: `PublicCancelPageRecurrCancelCancelSecretGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PublicCancelPageRecurrCancelCancelSecretGetErrorBody` | `algovoi_co_uk/errors/public_cancel_page_recurr_cancel_cancel_secret_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

