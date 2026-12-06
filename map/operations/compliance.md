<!-- Generated file — do not edit; regenerated with the SDK. -->

# Compliance — operations

Accessor: `client.compliance` · Source: `algovoi_co_uk/apis/compliance.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.compliance.attestation_compliance_attestation_get

- **Route**: `GET /compliance/attestation`
- **Server**: `default`
- **Signature**: `def attestation_compliance_attestation_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.compliance.get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get

- **Route**: `GET /v1/receipt/settlement-evidence/{settled_payment_ref}`
- **Server**: `default`
- **Signature**: `def get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get(settled_payment_ref: str, *, tenant_id: UUID | None = None, x_tenant_id: str | None = None, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `settled_payment_ref`
- **Params**: `settled_payment_ref` — path · `tenant_id` — query · `x_tenant_id` — header `x-tenant-id` · `authorization` — header
- **Returns (parsed)**: `SettlementEvidenceResponse`
- **Returns (raw)**: `ApiResult[SettlementEvidenceResponse, GetSettlementEvidenceV1ReceiptSettlementEvidenceSettledPaymentRefGetErrorBody]`
- **Error**: `GetSettlementEvidenceV1ReceiptSettlementEvidenceSettledPaymentRefGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SettlementEvidenceResponse` | `algovoi_co_uk/models/settlement_evidence_response.py` |
| `GetSettlementEvidenceV1ReceiptSettlementEvidenceSettledPaymentRefGetErrorBody` | `algovoi_co_uk/errors/get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.compliance.screen_compliance_screen_post

- **Route**: `POST /compliance/screen`
- **Server**: `default`
- **Signature**: `def screen_compliance_screen_post(body: ScreenRequest | ScreenRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ScreenResponse`
- **Returns (raw)**: `ApiResult[ScreenResponse, ScreenComplianceScreenPostErrorBody]`
- **Error**: `ScreenComplianceScreenPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScreenRequest` | `algovoi_co_uk/models/screen_request.py` |
| `ScreenRequestDict` | `algovoi_co_uk/models/screen_request.py` |
| `ScreenResponse` | `algovoi_co_uk/models/screen_response.py` |
| `ScreenComplianceScreenPostErrorBody` | `algovoi_co_uk/errors/screen_compliance_screen_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.compliance.trust_query_compliance_trust_query_post

- **Route**: `POST /compliance/trust-query`
- **Server**: `default`
- **Signature**: `def trust_query_compliance_trust_query_post(body: TrustQueryRequest | TrustQueryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `TrustQueryResponse`
- **Returns (raw)**: `ApiResult[TrustQueryResponse, TrustQueryComplianceTrustQueryPostErrorBody]`
- **Error**: `TrustQueryComplianceTrustQueryPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrustQueryRequest` | `algovoi_co_uk/models/trust_query_request.py` |
| `TrustQueryRequestDict` | `algovoi_co_uk/models/trust_query_request.py` |
| `TrustQueryResponse` | `algovoi_co_uk/models/trust_query_response.py` |
| `TrustQueryComplianceTrustQueryPostErrorBody` | `algovoi_co_uk/errors/trust_query_compliance_trust_query_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

### client.compliance.verify_receipt_v1_receipt_verify_post

- **Route**: `POST /v1/receipt/verify`
- **Server**: `default`
- **Signature**: `def verify_receipt_v1_receipt_verify_post(body: ReceiptVerifyRequest | ReceiptVerifyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ReceiptVerifyResponse`
- **Returns (raw)**: `ApiResult[ReceiptVerifyResponse, VerifyReceiptV1ReceiptVerifyPostErrorBody]`
- **Error**: `VerifyReceiptV1ReceiptVerifyPostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReceiptVerifyRequest` | `algovoi_co_uk/models/receipt_verify_request.py` |
| `ReceiptVerifyRequestDict` | `algovoi_co_uk/models/receipt_verify_request.py` |
| `ReceiptVerifyResponse` | `algovoi_co_uk/models/receipt_verify_response.py` |
| `VerifyReceiptV1ReceiptVerifyPostErrorBody` | `algovoi_co_uk/errors/verify_receipt_v1_receipt_verify_post_error.py` |
| `HttpValidationError` | `algovoi_co_uk/models/http_validation_error.py` |

