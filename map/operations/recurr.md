<!-- Generated file — do not edit; regenerated with the SDK. -->

# Recurr — operations

Accessor: `client.recurr` · Source: `algovoi_co_uk/apis/recurr.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.recurr.challenge_endpoint_v1_recurr_auth_challenge_post

- **Route**: `POST /v1/recurr/auth/challenge`
- **Server**: `default`
- **Signature**: `def challenge_endpoint_v1_recurr_auth_challenge_post(body: ChallengeRequest | ChallengeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ChallengeResponse`
- **Returns (raw)**: `ApiResult[ChallengeResponse, ChallengeEndpointV1RecurrAuthChallengePostErrorBody]`
- **Error**: `ChallengeEndpointV1RecurrAuthChallengePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ChallengeRequest` | `algovoi_co_uk/models/challenge_request.py` |
| `ChallengeRequestDict` | `algovoi_co_uk/models/challenge_request.py` |
| `ChallengeResponse` | `algovoi_co_uk/models/challenge_response.py` |
| `ChallengeEndpointV1RecurrAuthChallengePostErrorBody` | `algovoi_co_uk/errors/challenge_endpoint_v1_recurr_auth_challenge_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.recurr.my_invoices_v1_recurr_me_invoices_get

- **Route**: `GET /v1/recurr/me/invoices`
- **Server**: `default`
- **Signature**: `def my_invoices_v1_recurr_me_invoices_get(*, subscription_id: UUID | None = None, limit: int | None = 50, offset: int | None = 0, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `subscription_id` — query · `limit` — query · `offset` — query · `authorization` — header
- **Returns (parsed)**: `list[SubscriptionInvoiceResponse]`
- **Returns (raw)**: `ApiResult[list[SubscriptionInvoiceResponse], MyInvoicesV1RecurrMeInvoicesGetErrorBody]`
- **Error**: `MyInvoicesV1RecurrMeInvoicesGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionInvoiceResponse` | `algovoi_co_uk/models/subscription_invoice_response.py` |
| `MyInvoicesV1RecurrMeInvoicesGetErrorBody` | `algovoi_co_uk/errors/my_invoices_v1_recurr_me_invoices_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.recurr.my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post

- **Route**: `POST /v1/recurr/me/subscriptions/{subscription_id}/cancel`
- **Server**: `default`
- **Signature**: `def my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post(subscription_id: UUID, *, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subscription_id`
- **Params**: `subscription_id` — path · `authorization` — header
- **Returns (parsed)**: `SubscriptionResponse`
- **Returns (raw)**: `ApiResult[SubscriptionResponse, MySubscriptionCancelV1RecurrMeSubscriptionsSubscriptionIdCancelPostErrorBody]`
- **Error**: `MySubscriptionCancelV1RecurrMeSubscriptionsSubscriptionIdCancelPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionResponse` | `algovoi_co_uk/models/subscription_response.py` |
| `MySubscriptionCancelV1RecurrMeSubscriptionsSubscriptionIdCancelPostErrorBody` | `algovoi_co_uk/errors/my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.recurr.my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get

- **Route**: `GET /v1/recurr/me/subscriptions/{subscription_id}`
- **Server**: `default`
- **Signature**: `def my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get(subscription_id: UUID, *, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subscription_id`
- **Params**: `subscription_id` — path · `authorization` — header
- **Returns (parsed)**: `SubscriptionResponse`
- **Returns (raw)**: `ApiResult[SubscriptionResponse, MySubscriptionDetailV1RecurrMeSubscriptionsSubscriptionIdGetErrorBody]`
- **Error**: `MySubscriptionDetailV1RecurrMeSubscriptionsSubscriptionIdGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionResponse` | `algovoi_co_uk/models/subscription_response.py` |
| `MySubscriptionDetailV1RecurrMeSubscriptionsSubscriptionIdGetErrorBody` | `algovoi_co_uk/errors/my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.recurr.my_subscriptions_v1_recurr_me_subscriptions_get

- **Route**: `GET /v1/recurr/me/subscriptions`
- **Server**: `default`
- **Signature**: `def my_subscriptions_v1_recurr_me_subscriptions_get(*, status: str | None = None, limit: int | None = 50, offset: int | None = 0, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query · `limit` — query · `offset` — query · `authorization` — header
- **Returns (parsed)**: `list[SubscriptionResponse]`
- **Returns (raw)**: `ApiResult[list[SubscriptionResponse], MySubscriptionsV1RecurrMeSubscriptionsGetErrorBody]`
- **Error**: `MySubscriptionsV1RecurrMeSubscriptionsGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionResponse` | `algovoi_co_uk/models/subscription_response.py` |
| `MySubscriptionsV1RecurrMeSubscriptionsGetErrorBody` | `algovoi_co_uk/errors/my_subscriptions_v1_recurr_me_subscriptions_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.recurr.verify_endpoint_v1_recurr_auth_verify_post

- **Route**: `POST /v1/recurr/auth/verify`
- **Server**: `default`
- **Signature**: `def verify_endpoint_v1_recurr_auth_verify_post(body: VerifyRequest | VerifyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `VerifyResponse`
- **Returns (raw)**: `ApiResult[VerifyResponse, VerifyEndpointV1RecurrAuthVerifyPostErrorBody]`
- **Error**: `VerifyEndpointV1RecurrAuthVerifyPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VerifyRequest` | `algovoi_co_uk/models/verify_request.py` |
| `VerifyRequestDict` | `algovoi_co_uk/models/verify_request.py` |
| `VerifyResponse` | `algovoi_co_uk/models/verify_response.py` |
| `VerifyEndpointV1RecurrAuthVerifyPostErrorBody` | `algovoi_co_uk/errors/verify_endpoint_v1_recurr_auth_verify_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

