<!-- Generated file — do not edit; regenerated with the SDK. -->

# Mpp — operations

Accessor: `client.mpp` · Source: `algovoi_co_uk/apis/mpp.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.mpp.delete_mpp_probe

- **Route**: `DELETE /mpp/probe`
- **Server**: `default`
- **Signature**: `def delete_mpp_probe(*, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, DeleteMppProbeErrorBody]`
- **Error**: `DeleteMppProbeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [402, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMppProbeErrorBody` | `algovoi_co_uk/errors/delete_mpp_probe_error.py` |

### client.mpp.get_mpp_sub_by_resource_id

- **Route**: `GET /mpp/sub/{resource_id}`
- **Server**: `default`
- **Signature**: `def get_mpp_sub_by_resource_id(resource_id: str, *, tenant_id: UUID | None = None, authorization: str | None = None, idempotency_key: str | None = None, x_tenant_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_id`
- **Params**: `resource_id` — path · `tenant_id` — query · `authorization` — header · `idempotency_key` — header `Idempotency-Key` · `x_tenant_id` — header `x-tenant-id`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, GetMppSubByResourceIdErrorBody]`
- **Error**: `GetMppSubByResourceIdErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [402, anything unmapped]

| Type | Source |
| --- | --- |
| `GetMppSubByResourceIdErrorBody` | `algovoi_co_uk/errors/get_mpp_sub_by_resource_id_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.mpp.head_mpp_probe

- **Route**: `HEAD /mpp/probe`
- **Server**: `default`
- **Signature**: `def head_mpp_probe(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, HeadMppProbeErrorBody]`
- **Error**: `HeadMppProbeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [402, anything unmapped]

| Type | Source |
| --- | --- |
| `HeadMppProbeErrorBody` | `algovoi_co_uk/errors/head_mpp_probe_error.py` |

### client.mpp.mpp_challenge_mpp_challenge_post

- **Route**: `POST /mpp/challenge`
- **Server**: `default`
- **Signature**: `def mpp_challenge_mpp_challenge_post(body: MppChallengeRequest | MppChallengeRequestDict, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `MppChallengeResponse`
- **Returns (raw)**: `ApiResult[MppChallengeResponse, MppChallengeMppChallengePostErrorBody]`
- **Error**: `MppChallengeMppChallengePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MppChallengeRequest` | `algovoi_co_uk/models/mpp_challenge_request.py` |
| `MppChallengeRequestDict` | `algovoi_co_uk/models/mpp_challenge_request.py` |
| `MppChallengeResponse` | `algovoi_co_uk/models/mpp_challenge_response.py` |
| `MppChallengeMppChallengePostErrorBody` | `algovoi_co_uk/errors/mpp_challenge_mpp_challenge_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.mpp.mpp_probe_mpp_probe_delete

- **Route**: `GET /mpp/probe`
- **Server**: `default`
- **Signature**: `def mpp_probe_mpp_probe_delete(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, MppProbeMppProbeDeleteErrorBody]`
- **Error**: `MppProbeMppProbeDeleteErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [402, anything unmapped]

| Type | Source |
| --- | --- |
| `MppProbeMppProbeDeleteErrorBody` | `algovoi_co_uk/errors/mpp_probe_mpp_probe_delete_error.py` |

### client.mpp.mpp_resource_mpp_resource_id_get

- **Route**: `GET /mpp/{resource_id}`
- **Server**: `default`
- **Signature**: `def mpp_resource_mpp_resource_id_get(resource_id: str, *, tenant_id: UUID | None = None, authorization: str | None = None, x_tenant_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_id`
- **Params**: `resource_id` — path · `tenant_id` — query · `authorization` — header · `x_tenant_id` — header `x-tenant-id`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, MppResourceMppResourceIdGetErrorBody]`
- **Error**: `MppResourceMppResourceIdGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [402, anything unmapped]

| Type | Source |
| --- | --- |
| `MppResourceMppResourceIdGetErrorBody` | `algovoi_co_uk/errors/mpp_resource_mpp_resource_id_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.mpp.mpp_subscription_resource_mpp_sub_resource_id_post

- **Route**: `POST /mpp/sub/{resource_id}`
- **Server**: `default`
- **Signature**: `def mpp_subscription_resource_mpp_sub_resource_id_post(resource_id: str, *, tenant_id: UUID | None = None, authorization: str | None = None, idempotency_key: str | None = None, x_tenant_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_id`
- **Params**: `resource_id` — path · `tenant_id` — query · `authorization` — header · `idempotency_key` — header `Idempotency-Key` · `x_tenant_id` — header `x-tenant-id`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, MppSubscriptionResourceMppSubResourceIdPostErrorBody]`
- **Error**: `MppSubscriptionResourceMppSubResourceIdPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [402, anything unmapped]

| Type | Source |
| --- | --- |
| `MppSubscriptionResourceMppSubResourceIdPostErrorBody` | `algovoi_co_uk/errors/mpp_subscription_resource_mpp_sub_resource_id_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.mpp.mpp_verify_receipt_mpp_verify_receipt_post

- **Route**: `POST /mpp/verify/receipt`
- **Server**: `default`
- **Signature**: `def mpp_verify_receipt_mpp_verify_receipt_post(body: PayableReceiptVerifyRequest | PayableReceiptVerifyRequestDict, *, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, MppVerifyReceiptMppVerifyReceiptPostErrorBody]`
- **Error**: `MppVerifyReceiptMppVerifyReceiptPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PayableReceiptVerifyRequest` | `algovoi_co_uk/models/payable_receipt_verify_request.py` |
| `PayableReceiptVerifyRequestDict` | `algovoi_co_uk/models/payable_receipt_verify_request.py` |
| `MppVerifyReceiptMppVerifyReceiptPostErrorBody` | `algovoi_co_uk/errors/mpp_verify_receipt_mpp_verify_receipt_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.mpp.mpp_verify_rfc9421_mpp_verify_rfc9421_post

- **Route**: `POST /mpp/verify/rfc9421`
- **Server**: `default`
- **Signature**: `def mpp_verify_rfc9421_mpp_verify_rfc9421_post(body: PayableRfc9421VerifyRequest | PayableRfc9421VerifyRequestDict, *, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `authorization` — header · `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, MppVerifyRfc9421MppVerifyRfc9421PostErrorBody]`
- **Error**: `MppVerifyRfc9421MppVerifyRfc9421PostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PayableRfc9421VerifyRequest` | `algovoi_co_uk/models/payable_rfc9421_verify_request.py` |
| `PayableRfc9421VerifyRequestDict` | `algovoi_co_uk/models/payable_rfc9421_verify_request.py` |
| `MppVerifyRfc9421MppVerifyRfc9421PostErrorBody` | `algovoi_co_uk/errors/mpp_verify_rfc9421_mpp_verify_rfc9421_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.mpp.options_mpp_probe

- **Route**: `OPTIONS /mpp/probe`
- **Server**: `default`
- **Signature**: `def options_mpp_probe(*, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, OptionsMppProbeErrorBody]`
- **Error**: `OptionsMppProbeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [402, anything unmapped]

| Type | Source |
| --- | --- |
| `OptionsMppProbeErrorBody` | `algovoi_co_uk/errors/options_mpp_probe_error.py` |

### client.mpp.patch_mpp_probe

- **Route**: `PATCH /mpp/probe`
- **Server**: `default`
- **Signature**: `def patch_mpp_probe(*, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, PatchMppProbeErrorBody]`
- **Error**: `PatchMppProbeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [402, anything unmapped]

| Type | Source |
| --- | --- |
| `PatchMppProbeErrorBody` | `algovoi_co_uk/errors/patch_mpp_probe_error.py` |

### client.mpp.post_mpp_probe

- **Route**: `POST /mpp/probe`
- **Server**: `default`
- **Signature**: `def post_mpp_probe(*, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, PostMppProbeErrorBody]`
- **Error**: `PostMppProbeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [402, anything unmapped]

| Type | Source |
| --- | --- |
| `PostMppProbeErrorBody` | `algovoi_co_uk/errors/post_mpp_probe_error.py` |

### client.mpp.put_mpp_probe

- **Route**: `PUT /mpp/probe`
- **Server**: `default`
- **Signature**: `def put_mpp_probe(*, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, PutMppProbeErrorBody]`
- **Error**: `PutMppProbeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [402, anything unmapped]

| Type | Source |
| --- | --- |
| `PutMppProbeErrorBody` | `algovoi_co_uk/errors/put_mpp_probe_error.py` |

