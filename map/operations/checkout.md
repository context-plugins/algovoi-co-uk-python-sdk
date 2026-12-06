<!-- Generated file — do not edit; regenerated with the SDK. -->

# Checkout — operations

Accessor: `client.checkout` · Source: `algovoi_co_uk/apis/checkout.py` · 17 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.checkout.abandon_checkout_checkout_token_abandon_post

- **Route**: `POST /checkout/{token}/abandon`
- **Server**: `default`
- **Signature**: `def abandon_checkout_checkout_token_abandon_post(token: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`
- **Params**: `token` — path
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, AbandonCheckoutCheckoutTokenAbandonPostErrorBody]`
- **Error**: `AbandonCheckoutCheckoutTokenAbandonPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AbandonCheckoutCheckoutTokenAbandonPostErrorBody` | `algovoi_co_uk/errors/abandon_checkout_checkout_token_abandon_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.checkout.cancel_checkout_checkout_token_cancel_post

- **Route**: `POST /checkout/{token}/cancel`
- **Server**: `default`
- **Signature**: `def cancel_checkout_checkout_token_cancel_post(token: str, body: CancelCheckoutRequest | CancelCheckoutRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`, `body`
- **Params**: `token` — path · `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, CancelCheckoutCheckoutTokenCancelPostErrorBody]`
- **Error**: `CancelCheckoutCheckoutTokenCancelPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelCheckoutRequest` | `algovoi_co_uk/models/cancel_checkout_request.py` |
| `CancelCheckoutRequestDict` | `algovoi_co_uk/models/cancel_checkout_request.py` |
| `CancelCheckoutCheckoutTokenCancelPostErrorBody` | `algovoi_co_uk/errors/cancel_checkout_checkout_token_cancel_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.checkout.checkout_build_txn_checkout_token_build_txn_get

- **Route**: `GET /checkout/{token}/build-txn`
- **Server**: `default`
- **Signature**: `def checkout_build_txn_checkout_token_build_txn_get(token: str, sender: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`, `sender`
- **Params**: `token` — path · `sender` — query
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, CheckoutBuildTxnCheckoutTokenBuildTxnGetErrorBody]`
- **Error**: `CheckoutBuildTxnCheckoutTokenBuildTxnGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CheckoutBuildTxnCheckoutTokenBuildTxnGetErrorBody` | `algovoi_co_uk/errors/checkout_build_txn_checkout_token_build_txn_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.checkout.checkout_qr_checkout_token_qr_get

- **Route**: `GET /checkout/{token}/qr`
- **Server**: `default`
- **Signature**: `def checkout_qr_checkout_token_qr_get(token: str, data: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`, `data`
- **Params**: `token` — path · `data` — query
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, CheckoutQrCheckoutTokenQrGetErrorBody]`
- **Error**: `CheckoutQrCheckoutTokenQrGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CheckoutQrCheckoutTokenQrGetErrorBody` | `algovoi_co_uk/errors/checkout_qr_checkout_token_qr_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.checkout.checkout_status_checkout_token_status_get

- **Route**: `GET /checkout/{token}/status`
- **Server**: `default`
- **Signature**: `def checkout_status_checkout_token_status_get(token: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`
- **Params**: `token` — path
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, CheckoutStatusCheckoutTokenStatusGetErrorBody]`
- **Error**: `CheckoutStatusCheckoutTokenStatusGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CheckoutStatusCheckoutTokenStatusGetErrorBody` | `algovoi_co_uk/errors/checkout_status_checkout_token_status_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.checkout.checkout_submit_txn_checkout_token_submit_txn_post

- **Route**: `POST /checkout/{token}/submit-txn`
- **Server**: `default`
- **Signature**: `def checkout_submit_txn_checkout_token_submit_txn_post(token: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`
- **Params**: `token` — path
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, CheckoutSubmitTxnCheckoutTokenSubmitTxnPostErrorBody]`
- **Error**: `CheckoutSubmitTxnCheckoutTokenSubmitTxnPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CheckoutSubmitTxnCheckoutTokenSubmitTxnPostErrorBody` | `algovoi_co_uk/errors/checkout_submit_txn_checkout_token_submit_txn_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.checkout.detect_payment_checkout_token_detect_get

- **Route**: `GET /checkout/{token}/detect`
- **Server**: `default`
- **Signature**: `def detect_payment_checkout_token_detect_get(token: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`
- **Params**: `token` — path
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, DetectPaymentCheckoutTokenDetectGetErrorBody]`
- **Error**: `DetectPaymentCheckoutTokenDetectGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectPaymentCheckoutTokenDetectGetErrorBody` | `algovoi_co_uk/errors/detect_payment_checkout_token_detect_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.checkout.submit_sponsored_checkout_token_submit_sponsored_post

- **Route**: `POST /checkout/{token}/submit-sponsored`
- **Server**: `default`
- **Signature**: `def submit_sponsored_checkout_token_submit_sponsored_post(token: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`, `body`
- **Params**: `token` — path · `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, SubmitSponsoredCheckoutTokenSubmitSponsoredPostErrorBody]`
- **Error**: `SubmitSponsoredCheckoutTokenSubmitSponsoredPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubmitSponsoredCheckoutTokenSubmitSponsoredPostErrorBody` | `algovoi_co_uk/errors/submit_sponsored_checkout_token_submit_sponsored_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.checkout.verify_checkout_checkout_token_verify_post

- **Route**: `POST /checkout/{token}/verify`
- **Server**: `default`
- **Signature**: `def verify_checkout_checkout_token_verify_post(token: str, body: CheckoutVerifyRequest | CheckoutVerifyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`, `body`
- **Params**: `token` — path · `body` — JSON body
- **Returns (parsed)**: `CheckoutVerifyResponse`
- **Returns (raw)**: `ApiResult[CheckoutVerifyResponse, VerifyCheckoutCheckoutTokenVerifyPostErrorBody]`
- **Error**: `VerifyCheckoutCheckoutTokenVerifyPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CheckoutVerifyRequest` | `algovoi_co_uk/models/checkout_verify_request.py` |
| `CheckoutVerifyRequestDict` | `algovoi_co_uk/models/checkout_verify_request.py` |
| `CheckoutVerifyResponse` | `algovoi_co_uk/models/checkout_verify_response.py` |
| `VerifyCheckoutCheckoutTokenVerifyPostErrorBody` | `algovoi_co_uk/errors/verify_checkout_checkout_token_verify_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.checkout.xchain_bridge_info_checkout_token_xchain_bridge_info_get

- **Route**: `GET /checkout/{token}/xchain/bridge-info`
- **Server**: `default`
- **Signature**: `def xchain_bridge_info_checkout_token_xchain_bridge_info_get(token: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`
- **Params**: `token` — path
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, XchainBridgeInfoCheckoutTokenXchainBridgeInfoGetErrorBody]`
- **Error**: `XchainBridgeInfoCheckoutTokenXchainBridgeInfoGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XchainBridgeInfoCheckoutTokenXchainBridgeInfoGetErrorBody` | `algovoi_co_uk/errors/xchain_bridge_info_checkout_token_xchain_bridge_info_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.checkout.xchain_bridge_send_checkout_token_xchain_bridge_send_post

- **Route**: `POST /checkout/{token}/xchain/bridge-send`
- **Server**: `default`
- **Signature**: `def xchain_bridge_send_checkout_token_xchain_bridge_send_post(token: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`
- **Params**: `token` — path
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, XchainBridgeSendCheckoutTokenXchainBridgeSendPostErrorBody]`
- **Error**: `XchainBridgeSendCheckoutTokenXchainBridgeSendPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XchainBridgeSendCheckoutTokenXchainBridgeSendPostErrorBody` | `algovoi_co_uk/errors/xchain_bridge_send_checkout_token_xchain_bridge_send_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.checkout.xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get

- **Route**: `GET /checkout/{token}/xchain/bridge-status/{tx_hash}`
- **Server**: `default`
- **Signature**: `def xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get(token: str, tx_hash: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`, `tx_hash`
- **Params**: `token` — path · `tx_hash` — path
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, XchainBridgeStatusCheckoutTokenXchainBridgeStatusTxHashGetErrorBody]`
- **Error**: `XchainBridgeStatusCheckoutTokenXchainBridgeStatusTxHashGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XchainBridgeStatusCheckoutTokenXchainBridgeStatusTxHashGetErrorBody` | `algovoi_co_uk/errors/xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.checkout.xchain_optin_submit_checkout_token_xchain_optin_submit_post

- **Route**: `POST /checkout/{token}/xchain/optin-submit`
- **Server**: `default`
- **Signature**: `def xchain_optin_submit_checkout_token_xchain_optin_submit_post(token: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`
- **Params**: `token` — path
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, XchainOptinSubmitCheckoutTokenXchainOptinSubmitPostErrorBody]`
- **Error**: `XchainOptinSubmitCheckoutTokenXchainOptinSubmitPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XchainOptinSubmitCheckoutTokenXchainOptinSubmitPostErrorBody` | `algovoi_co_uk/errors/xchain_optin_submit_checkout_token_xchain_optin_submit_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.checkout.xchain_prepare_checkout_token_xchain_prepare_post

- **Route**: `POST /checkout/{token}/xchain/prepare`
- **Server**: `default`
- **Signature**: `def xchain_prepare_checkout_token_xchain_prepare_post(token: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`
- **Params**: `token` — path
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, XchainPrepareCheckoutTokenXchainPreparePostErrorBody]`
- **Error**: `XchainPrepareCheckoutTokenXchainPreparePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XchainPrepareCheckoutTokenXchainPreparePostErrorBody` | `algovoi_co_uk/errors/xchain_prepare_checkout_token_xchain_prepare_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.checkout.xchain_prepare_optin_checkout_token_xchain_prepare_optin_post

- **Route**: `POST /checkout/{token}/xchain/prepare-optin`
- **Server**: `default`
- **Signature**: `def xchain_prepare_optin_checkout_token_xchain_prepare_optin_post(token: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`
- **Params**: `token` — path
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, XchainPrepareOptinCheckoutTokenXchainPrepareOptinPostErrorBody]`
- **Error**: `XchainPrepareOptinCheckoutTokenXchainPrepareOptinPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XchainPrepareOptinCheckoutTokenXchainPrepareOptinPostErrorBody` | `algovoi_co_uk/errors/xchain_prepare_optin_checkout_token_xchain_prepare_optin_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.checkout.xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post

- **Route**: `POST /checkout/{token}/xchain/source-tx-recorded`
- **Server**: `default`
- **Signature**: `def xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post(token: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`
- **Params**: `token` — path
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, XchainSourceTxRecordedCheckoutTokenXchainSourceTxRecordedPostErrorBody]`
- **Error**: `XchainSourceTxRecordedCheckoutTokenXchainSourceTxRecordedPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XchainSourceTxRecordedCheckoutTokenXchainSourceTxRecordedPostErrorBody` | `algovoi_co_uk/errors/xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.checkout.xchain_submit_checkout_token_xchain_submit_post

- **Route**: `POST /checkout/{token}/xchain/submit`
- **Server**: `default`
- **Signature**: `def xchain_submit_checkout_token_xchain_submit_post(token: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `token`
- **Params**: `token` — path
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, XchainSubmitCheckoutTokenXchainSubmitPostErrorBody]`
- **Error**: `XchainSubmitCheckoutTokenXchainSubmitPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XchainSubmitCheckoutTokenXchainSubmitPostErrorBody` | `algovoi_co_uk/errors/xchain_submit_checkout_token_xchain_submit_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

