from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get_error import (
    GetSettlementEvidenceV1ReceiptSettlementEvidenceSettledPaymentRefGetErrorBody,
    get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get_error_mapper,
)
from ..errors.screen_compliance_screen_post_error import (
    ScreenComplianceScreenPostErrorBody,
    screen_compliance_screen_post_error_mapper,
)
from ..errors.trust_query_compliance_trust_query_post_error import (
    TrustQueryComplianceTrustQueryPostErrorBody,
    trust_query_compliance_trust_query_post_error_mapper,
)
from ..errors.verify_receipt_v1_receipt_verify_post_error import (
    VerifyReceiptV1ReceiptVerifyPostErrorBody,
    verify_receipt_v1_receipt_verify_post_error_mapper,
)
from ..models.receipt_verify_request import ReceiptVerifyRequest, ReceiptVerifyRequestDict
from ..models.receipt_verify_response import ReceiptVerifyResponse
from ..models.screen_request import ScreenRequest, ScreenRequestDict
from ..models.screen_response import ScreenResponse
from ..models.settlement_evidence_response import SettlementEvidenceResponse
from ..models.trust_query_request import TrustQueryRequest, TrustQueryRequestDict
from ..models.trust_query_response import TrustQueryResponse
from ..server.server import Server


class Compliance:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = ComplianceWithRawResponse(client, server)

    def attestation_compliance_attestation_get(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Return the gateway's full compliance posture as a verifiable transparency surface. Free, no rate limit
        (cached server-side).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.attestation_compliance_attestation_get(request_options=request_options))

    def get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get(
        self,
        settled_payment_ref: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SettlementEvidenceResponse:
        """Returns the settlement-evidence capture status for one of the calling tenant's settled payments, keyed on its
        content-addressed settled_payment_ref. When status is 'captured', includes chain_binding = {scheme,
        bundle_sha256, bundle} — an offline-verifiable avm-proofpack state-proof bundle. Only the owning tenant may
        fetch its evidence.

        Args:
            settled_payment_ref: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get(
                settled_payment_ref,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def screen_compliance_screen_post(
        self, body: ScreenRequest | ScreenRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ScreenResponse:
        """Pre-payment recipient screen. Returns a SAMLA-compliant verdict.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(self._with_raw_response.screen_compliance_screen_post(body, request_options=request_options))

    def trust_query_compliance_trust_query_post(
        self, body: TrustQueryRequest | TrustQueryRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> TrustQueryResponse:
        """Composite trust verdict over a chain of substrate receipts.

        Submit decoded compliance receipts, settlement attestations, refund receipts, and/or cancellation receipts.
        Returns TRUSTED/PROVISIONAL/INSUFFICIENT_EVIDENCE/ UNTRUSTED plus a content-addressed composite_hash and a
        signed CtqResponse.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.trust_query_compliance_trust_query_post(body, request_options=request_options)
        )

    def verify_receipt_v1_receipt_verify_post(
        self,
        body: ReceiptVerifyRequest | ReceiptVerifyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReceiptVerifyResponse:
        """Cryptographically verifies a compact JWS compliance receipt or settlement attestation. Checks signature,
        algorithm whitelist, canon_version registry, JCS re-canonicalisation, required fields, and optionally
        payment_hash binding.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.verify_receipt_v1_receipt_verify_post(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ComplianceWithRawResponse:
        return self._with_raw_response


class AsyncCompliance:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncComplianceWithRawResponse(client, server)

    async def attestation_compliance_attestation_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Return the gateway's full compliance posture as a verifiable transparency surface. Free, no rate limit
        (cached server-side).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.attestation_compliance_attestation_get(request_options=request_options)
        )

    async def get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get(
        self,
        settled_payment_ref: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SettlementEvidenceResponse:
        """Returns the settlement-evidence capture status for one of the calling tenant's settled payments, keyed on its
        content-addressed settled_payment_ref. When status is 'captured', includes chain_binding = {scheme,
        bundle_sha256, bundle} — an offline-verifiable avm-proofpack state-proof bundle. Only the owning tenant may
        fetch its evidence.

        Args:
            settled_payment_ref: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get(
                settled_payment_ref,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def screen_compliance_screen_post(
        self, body: ScreenRequest | ScreenRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ScreenResponse:
        """Pre-payment recipient screen. Returns a SAMLA-compliant verdict.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.screen_compliance_screen_post(body, request_options=request_options)
        )

    async def trust_query_compliance_trust_query_post(
        self,
        body: TrustQueryRequest | TrustQueryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TrustQueryResponse:
        """Composite trust verdict over a chain of substrate receipts.

        Submit decoded compliance receipts, settlement attestations, refund receipts, and/or cancellation receipts.
        Returns TRUSTED/PROVISIONAL/INSUFFICIENT_EVIDENCE/ UNTRUSTED plus a content-addressed composite_hash and a
        signed CtqResponse.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.trust_query_compliance_trust_query_post(body, request_options=request_options)
        )

    async def verify_receipt_v1_receipt_verify_post(
        self,
        body: ReceiptVerifyRequest | ReceiptVerifyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReceiptVerifyResponse:
        """Cryptographically verifies a compact JWS compliance receipt or settlement attestation. Checks signature,
        algorithm whitelist, canon_version registry, JCS re-canonicalisation, required fields, and optionally
        payment_hash binding.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.verify_receipt_v1_receipt_verify_post(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncComplianceWithRawResponse:
        return self._with_raw_response


class ComplianceWithRawResponse(BaseRawResponse[RawClient, Server]):
    def attestation_compliance_attestation_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Return the gateway's full compliance posture as a verifiable transparency surface. Free, no rate limit
        (cached server-side).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/compliance/attestation"),
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get(
        self,
        settled_payment_ref: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        SettlementEvidenceResponse, GetSettlementEvidenceV1ReceiptSettlementEvidenceSettledPaymentRefGetErrorBody
    ]:
        """Returns the settlement-evidence capture status for one of the calling tenant's settled payments, keyed on its
        content-addressed settled_payment_ref. When status is 'captured', includes chain_binding = {scheme,
        bundle_sha256, bundle} — an offline-verifiable avm-proofpack state-proof bundle. Only the owning tenant may
        fetch its evidence.

        Args:
            settled_payment_ref: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/receipt/settlement-evidence/{settled_payment_ref}"),
            path_params=[param[str]("settled_payment_ref", settled_payment_ref)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=json_decoder[SettlementEvidenceResponse],
            error_mapper=get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get_error_mapper,
            request_options=request_options,
        )

    def screen_compliance_screen_post(
        self, body: ScreenRequest | ScreenRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ScreenResponse, ScreenComplianceScreenPostErrorBody]:
        """Pre-payment recipient screen. Returns a SAMLA-compliant verdict.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/compliance/screen"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ScreenRequest | ScreenRequestDict](body),
            decoder=json_decoder[ScreenResponse],
            error_mapper=screen_compliance_screen_post_error_mapper,
            request_options=request_options,
        )

    def trust_query_compliance_trust_query_post(
        self, body: TrustQueryRequest | TrustQueryRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TrustQueryResponse, TrustQueryComplianceTrustQueryPostErrorBody]:
        """Composite trust verdict over a chain of substrate receipts.

        Submit decoded compliance receipts, settlement attestations, refund receipts, and/or cancellation receipts.
        Returns TRUSTED/PROVISIONAL/INSUFFICIENT_EVIDENCE/ UNTRUSTED plus a content-addressed composite_hash and a
        signed CtqResponse.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/compliance/trust-query"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrustQueryRequest | TrustQueryRequestDict](body),
            decoder=json_decoder[TrustQueryResponse],
            error_mapper=trust_query_compliance_trust_query_post_error_mapper,
            request_options=request_options,
        )

    def verify_receipt_v1_receipt_verify_post(
        self,
        body: ReceiptVerifyRequest | ReceiptVerifyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReceiptVerifyResponse, VerifyReceiptV1ReceiptVerifyPostErrorBody]:
        """Cryptographically verifies a compact JWS compliance receipt or settlement attestation. Checks signature,
        algorithm whitelist, canon_version registry, JCS re-canonicalisation, required fields, and optionally
        payment_hash binding.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/receipt/verify"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReceiptVerifyRequest | ReceiptVerifyRequestDict](body),
            decoder=json_decoder[ReceiptVerifyResponse],
            error_mapper=verify_receipt_v1_receipt_verify_post_error_mapper,
            request_options=request_options,
        )


class AsyncComplianceWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def attestation_compliance_attestation_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Return the gateway's full compliance posture as a verifiable transparency surface. Free, no rate limit
        (cached server-side).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/compliance/attestation"),
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get(
        self,
        settled_payment_ref: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        SettlementEvidenceResponse, GetSettlementEvidenceV1ReceiptSettlementEvidenceSettledPaymentRefGetErrorBody
    ]:
        """Returns the settlement-evidence capture status for one of the calling tenant's settled payments, keyed on its
        content-addressed settled_payment_ref. When status is 'captured', includes chain_binding = {scheme,
        bundle_sha256, bundle} — an offline-verifiable avm-proofpack state-proof bundle. Only the owning tenant may
        fetch its evidence.

        Args:
            settled_payment_ref: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/receipt/settlement-evidence/{settled_payment_ref}"),
            path_params=[param[str]("settled_payment_ref", settled_payment_ref)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[SettlementEvidenceResponse],
            error_mapper=get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get_error_mapper,
            request_options=request_options,
        )

    async def screen_compliance_screen_post(
        self, body: ScreenRequest | ScreenRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ScreenResponse, ScreenComplianceScreenPostErrorBody]:
        """Pre-payment recipient screen. Returns a SAMLA-compliant verdict.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/compliance/screen"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ScreenRequest | ScreenRequestDict](body),
            decoder=async_json_decoder[ScreenResponse],
            error_mapper=screen_compliance_screen_post_error_mapper,
            request_options=request_options,
        )

    async def trust_query_compliance_trust_query_post(
        self,
        body: TrustQueryRequest | TrustQueryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustQueryResponse, TrustQueryComplianceTrustQueryPostErrorBody]:
        """Composite trust verdict over a chain of substrate receipts.

        Submit decoded compliance receipts, settlement attestations, refund receipts, and/or cancellation receipts.
        Returns TRUSTED/PROVISIONAL/INSUFFICIENT_EVIDENCE/ UNTRUSTED plus a content-addressed composite_hash and a
        signed CtqResponse.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/compliance/trust-query"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrustQueryRequest | TrustQueryRequestDict](body),
            decoder=async_json_decoder[TrustQueryResponse],
            error_mapper=trust_query_compliance_trust_query_post_error_mapper,
            request_options=request_options,
        )

    async def verify_receipt_v1_receipt_verify_post(
        self,
        body: ReceiptVerifyRequest | ReceiptVerifyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReceiptVerifyResponse, VerifyReceiptV1ReceiptVerifyPostErrorBody]:
        """Cryptographically verifies a compact JWS compliance receipt or settlement attestation. Checks signature,
        algorithm whitelist, canon_version registry, JCS re-canonicalisation, required fields, and optionally
        payment_hash binding.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/receipt/verify"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReceiptVerifyRequest | ReceiptVerifyRequestDict](body),
            decoder=async_json_decoder[ReceiptVerifyResponse],
            error_mapper=verify_receipt_v1_receipt_verify_post_error_mapper,
            request_options=request_options,
        )
