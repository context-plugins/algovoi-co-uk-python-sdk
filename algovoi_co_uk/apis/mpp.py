from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_mpp_probe_error import DeleteMppProbeErrorBody, delete_mpp_probe_error_mapper
from ..errors.get_mpp_sub_by_resource_id_error import (
    GetMppSubByResourceIdErrorBody,
    get_mpp_sub_by_resource_id_error_mapper,
)
from ..errors.head_mpp_probe_error import HeadMppProbeErrorBody, head_mpp_probe_error_mapper
from ..errors.mpp_challenge_mpp_challenge_post_error import (
    MppChallengeMppChallengePostErrorBody,
    mpp_challenge_mpp_challenge_post_error_mapper,
)
from ..errors.mpp_probe_mpp_probe_delete_error import (
    MppProbeMppProbeDeleteErrorBody,
    mpp_probe_mpp_probe_delete_error_mapper,
)
from ..errors.mpp_resource_mpp_resource_id_get_error import (
    MppResourceMppResourceIdGetErrorBody,
    mpp_resource_mpp_resource_id_get_error_mapper,
)
from ..errors.mpp_subscription_resource_mpp_sub_resource_id_post_error import (
    MppSubscriptionResourceMppSubResourceIdPostErrorBody,
    mpp_subscription_resource_mpp_sub_resource_id_post_error_mapper,
)
from ..errors.mpp_verify_receipt_mpp_verify_receipt_post_error import (
    MppVerifyReceiptMppVerifyReceiptPostErrorBody,
    mpp_verify_receipt_mpp_verify_receipt_post_error_mapper,
)
from ..errors.mpp_verify_rfc9421_mpp_verify_rfc9421_post_error import (
    MppVerifyRfc9421MppVerifyRfc9421PostErrorBody,
    mpp_verify_rfc9421_mpp_verify_rfc9421_post_error_mapper,
)
from ..errors.options_mpp_probe_error import OptionsMppProbeErrorBody, options_mpp_probe_error_mapper
from ..errors.patch_mpp_probe_error import PatchMppProbeErrorBody, patch_mpp_probe_error_mapper
from ..errors.post_mpp_probe_error import PostMppProbeErrorBody, post_mpp_probe_error_mapper
from ..errors.put_mpp_probe_error import PutMppProbeErrorBody, put_mpp_probe_error_mapper
from ..models.mpp_challenge_request import MppChallengeRequest, MppChallengeRequestDict
from ..models.mpp_challenge_response import MppChallengeResponse
from ..models.payable_receipt_verify_request import PayableReceiptVerifyRequest, PayableReceiptVerifyRequestDict
from ..models.payable_rfc9421_verify_request import PayableRfc9421VerifyRequest, PayableRfc9421VerifyRequestDict
from ..server.server import Server


class Mpp:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = MppWithRawResponse(client, server)

    def delete_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Payment Required — WWW-Authenticate: Payment ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_mpp_probe(body=body, request_options=request_options))

    def get_mpp_sub_by_resource_id(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        authorization: str | None = None,
        idempotency_key: str | None = None,
        x_tenant_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """MPP subscription gate (API key auth).

        No proof → 402 + intent="subscription" challenge with periodCount/periodUnit. Credential present → verify
        authority tx → create MppSubscription → return subscriptionId.

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            idempotency_key: Value sent with the request.
            x_tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error Payment Required — subscription challenge ``error`` is ``HttpValidationError |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_mpp_sub_by_resource_id(
                resource_id,
                tenant_id=tenant_id,
                authorization=authorization,
                idempotency_key=idempotency_key,
                x_tenant_id=x_tenant_id,
                request_options=request_options,
            ),
        )

    def head_mpp_probe(self, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Payment Required — WWW-Authenticate: Payment ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.head_mpp_probe(request_options=request_options))

    def mpp_challenge_mpp_challenge_post(
        self,
        body: MppChallengeRequest | MppChallengeRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MppChallengeResponse:
        """Explicit challenge pre-fetch for MPP agents that want to obtain a challenge token before building their
        payment transaction.

        Returns the same challenge object that GET /mpp/{resource_id} returns in its 401 body, allowing agents to
        pipeline challenge fetch → pay → proof submission without the round-trip to the resource endpoint.

        Args:
            body: The request body.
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
            self._with_raw_response.mpp_challenge_mpp_challenge_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def mpp_probe_mpp_probe_delete(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Payment Required — WWW-Authenticate: Payment ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.mpp_probe_mpp_probe_delete(request_options=request_options))

    def mpp_resource_mpp_resource_id_get(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        authorization: str | None = None,
        x_tenant_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """IETF draft-httpauth-payment resource gate.

        No Authorization header → HTTP 401 + WWW-Authenticate: Payment challenge. Authorization: Payment → validate
        challenge echo → verify on-chain → HTTP 200.

        The x402 /protected/{resource_id} endpoint is completely unchanged.

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            x_tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error Payment Required ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.mpp_resource_mpp_resource_id_get(
                resource_id,
                tenant_id=tenant_id,
                authorization=authorization,
                x_tenant_id=x_tenant_id,
                request_options=request_options,
            ),
        )

    def mpp_subscription_resource_mpp_sub_resource_id_post(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        authorization: str | None = None,
        idempotency_key: str | None = None,
        x_tenant_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """MPP subscription gate (API key auth).

        No proof → 402 + intent="subscription" challenge with periodCount/periodUnit. Credential present → verify
        authority tx → create MppSubscription → return subscriptionId.

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            idempotency_key: Value sent with the request.
            x_tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error Payment Required — subscription challenge ``error`` is ``HttpValidationError |
                RawError``."""
        return unwrap(
            self._with_raw_response.mpp_subscription_resource_mpp_sub_resource_id_post(
                resource_id,
                tenant_id=tenant_id,
                authorization=authorization,
                idempotency_key=idempotency_key,
                x_tenant_id=x_tenant_id,
                request_options=request_options,
            ),
        )

    def mpp_verify_receipt_mpp_verify_receipt_post(
        self,
        body: PayableReceiptVerifyRequest | PayableReceiptVerifyRequestDict,
        *,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.mpp_verify_receipt_mpp_verify_receipt_post(
                body, authorization=authorization, request_options=request_options
            ),
        )

    def mpp_verify_rfc9421_mpp_verify_rfc9421_post(
        self,
        body: PayableRfc9421VerifyRequest | PayableRfc9421VerifyRequestDict,
        *,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.mpp_verify_rfc9421_mpp_verify_rfc9421_post(
                body, authorization=authorization, request_options=request_options
            ),
        )

    def options_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Payment Required — WWW-Authenticate: Payment ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.options_mpp_probe(body=body, request_options=request_options))

    def patch_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Payment Required — WWW-Authenticate: Payment ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.patch_mpp_probe(body=body, request_options=request_options))

    def post_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Payment Required — WWW-Authenticate: Payment ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.post_mpp_probe(body=body, request_options=request_options))

    def put_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Payment Required — WWW-Authenticate: Payment ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_mpp_probe(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> MppWithRawResponse:
        return self._with_raw_response


class AsyncMpp:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncMppWithRawResponse(client, server)

    async def delete_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Payment Required — WWW-Authenticate: Payment ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_mpp_probe(body=body, request_options=request_options))

    async def get_mpp_sub_by_resource_id(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        authorization: str | None = None,
        idempotency_key: str | None = None,
        x_tenant_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """MPP subscription gate (API key auth).

        No proof → 402 + intent="subscription" challenge with periodCount/periodUnit. Credential present → verify
        authority tx → create MppSubscription → return subscriptionId.

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            idempotency_key: Value sent with the request.
            x_tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error Payment Required — subscription challenge ``error`` is ``HttpValidationError |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_mpp_sub_by_resource_id(
                resource_id,
                tenant_id=tenant_id,
                authorization=authorization,
                idempotency_key=idempotency_key,
                x_tenant_id=x_tenant_id,
                request_options=request_options,
            ),
        )

    async def head_mpp_probe(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Payment Required — WWW-Authenticate: Payment ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.head_mpp_probe(request_options=request_options))

    async def mpp_challenge_mpp_challenge_post(
        self,
        body: MppChallengeRequest | MppChallengeRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MppChallengeResponse:
        """Explicit challenge pre-fetch for MPP agents that want to obtain a challenge token before building their
        payment transaction.

        Returns the same challenge object that GET /mpp/{resource_id} returns in its 401 body, allowing agents to
        pipeline challenge fetch → pay → proof submission without the round-trip to the resource endpoint.

        Args:
            body: The request body.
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
            await self._with_raw_response.mpp_challenge_mpp_challenge_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def mpp_probe_mpp_probe_delete(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Any:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Payment Required — WWW-Authenticate: Payment ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.mpp_probe_mpp_probe_delete(request_options=request_options))

    async def mpp_resource_mpp_resource_id_get(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        authorization: str | None = None,
        x_tenant_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """IETF draft-httpauth-payment resource gate.

        No Authorization header → HTTP 401 + WWW-Authenticate: Payment challenge. Authorization: Payment → validate
        challenge echo → verify on-chain → HTTP 200.

        The x402 /protected/{resource_id} endpoint is completely unchanged.

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            x_tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error Payment Required ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.mpp_resource_mpp_resource_id_get(
                resource_id,
                tenant_id=tenant_id,
                authorization=authorization,
                x_tenant_id=x_tenant_id,
                request_options=request_options,
            ),
        )

    async def mpp_subscription_resource_mpp_sub_resource_id_post(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        authorization: str | None = None,
        idempotency_key: str | None = None,
        x_tenant_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """MPP subscription gate (API key auth).

        No proof → 402 + intent="subscription" challenge with periodCount/periodUnit. Credential present → verify
        authority tx → create MppSubscription → return subscriptionId.

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            idempotency_key: Value sent with the request.
            x_tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error Payment Required — subscription challenge ``error`` is ``HttpValidationError |
                RawError``."""
        return unwrap(
            await self._with_raw_response.mpp_subscription_resource_mpp_sub_resource_id_post(
                resource_id,
                tenant_id=tenant_id,
                authorization=authorization,
                idempotency_key=idempotency_key,
                x_tenant_id=x_tenant_id,
                request_options=request_options,
            ),
        )

    async def mpp_verify_receipt_mpp_verify_receipt_post(
        self,
        body: PayableReceiptVerifyRequest | PayableReceiptVerifyRequestDict,
        *,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.mpp_verify_receipt_mpp_verify_receipt_post(
                body, authorization=authorization, request_options=request_options
            ),
        )

    async def mpp_verify_rfc9421_mpp_verify_rfc9421_post(
        self,
        body: PayableRfc9421VerifyRequest | PayableRfc9421VerifyRequestDict,
        *,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.mpp_verify_rfc9421_mpp_verify_rfc9421_post(
                body, authorization=authorization, request_options=request_options
            ),
        )

    async def options_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Payment Required — WWW-Authenticate: Payment ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.options_mpp_probe(body=body, request_options=request_options))

    async def patch_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Payment Required — WWW-Authenticate: Payment ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.patch_mpp_probe(body=body, request_options=request_options))

    async def post_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Payment Required — WWW-Authenticate: Payment ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.post_mpp_probe(body=body, request_options=request_options))

    async def put_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Payment Required — WWW-Authenticate: Payment ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_mpp_probe(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMppWithRawResponse:
        return self._with_raw_response


class MppWithRawResponse(BaseRawResponse[RawClient, Server]):
    def delete_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, DeleteMppProbeErrorBody]:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/mpp/probe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any] | None](body),
            decoder=json_decoder[Any],
            error_mapper=delete_mpp_probe_error_mapper,
            request_options=request_options,
        )

    def get_mpp_sub_by_resource_id(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        authorization: str | None = None,
        idempotency_key: str | None = None,
        x_tenant_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, GetMppSubByResourceIdErrorBody]:
        """MPP subscription gate (API key auth).

        No proof → 402 + intent="subscription" challenge with periodCount/periodUnit. Credential present → verify
        authority tx → create MppSubscription → return subscriptionId.

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            idempotency_key: Value sent with the request.
            x_tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/mpp/sub/{resource_id}"),
            path_params=[param[str]("resource_id", resource_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("authorization", authorization),
                param[str | None]("Idempotency-Key", idempotency_key),
                param[str | None]("x-tenant-id", x_tenant_id),
            ],
            decoder=json_decoder[Any],
            error_mapper=get_mpp_sub_by_resource_id_error_mapper,
            request_options=request_options,
        )

    def head_mpp_probe(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, HeadMppProbeErrorBody]:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="HEAD",
            url_template=self._server.default("/mpp/probe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=head_mpp_probe_error_mapper,
            request_options=request_options,
        )

    def mpp_challenge_mpp_challenge_post(
        self,
        body: MppChallengeRequest | MppChallengeRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MppChallengeResponse, MppChallengeMppChallengePostErrorBody]:
        """Explicit challenge pre-fetch for MPP agents that want to obtain a challenge token before building their
        payment transaction.

        Returns the same challenge object that GET /mpp/{resource_id} returns in its 401 body, allowing agents to
        pipeline challenge fetch → pay → proof submission without the round-trip to the resource endpoint.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/mpp/challenge"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[MppChallengeRequest | MppChallengeRequestDict](body),
            decoder=json_decoder[MppChallengeResponse],
            error_mapper=mpp_challenge_mpp_challenge_post_error_mapper,
            request_options=request_options,
        )

    def mpp_probe_mpp_probe_delete(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, MppProbeMppProbeDeleteErrorBody]:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/mpp/probe"),
            decoder=json_decoder[Any],
            error_mapper=mpp_probe_mpp_probe_delete_error_mapper,
            request_options=request_options,
        )

    def mpp_resource_mpp_resource_id_get(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        authorization: str | None = None,
        x_tenant_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, MppResourceMppResourceIdGetErrorBody]:
        """IETF draft-httpauth-payment resource gate.

        No Authorization header → HTTP 401 + WWW-Authenticate: Payment challenge. Authorization: Payment → validate
        challenge echo → verify on-chain → HTTP 200.

        The x402 /protected/{resource_id} endpoint is completely unchanged.

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            x_tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/mpp/{resource_id}"),
            path_params=[param[str]("resource_id", resource_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("authorization", authorization), param[str | None]("x-tenant-id", x_tenant_id)],
            decoder=json_decoder[Any],
            error_mapper=mpp_resource_mpp_resource_id_get_error_mapper,
            request_options=request_options,
        )

    def mpp_subscription_resource_mpp_sub_resource_id_post(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        authorization: str | None = None,
        idempotency_key: str | None = None,
        x_tenant_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, MppSubscriptionResourceMppSubResourceIdPostErrorBody]:
        """MPP subscription gate (API key auth).

        No proof → 402 + intent="subscription" challenge with periodCount/periodUnit. Credential present → verify
        authority tx → create MppSubscription → return subscriptionId.

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            idempotency_key: Value sent with the request.
            x_tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/mpp/sub/{resource_id}"),
            path_params=[param[str]("resource_id", resource_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("authorization", authorization),
                param[str | None]("Idempotency-Key", idempotency_key),
                param[str | None]("x-tenant-id", x_tenant_id),
            ],
            decoder=json_decoder[Any],
            error_mapper=mpp_subscription_resource_mpp_sub_resource_id_post_error_mapper,
            request_options=request_options,
        )

    def mpp_verify_receipt_mpp_verify_receipt_post(
        self,
        body: PayableReceiptVerifyRequest | PayableReceiptVerifyRequestDict,
        *,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, MppVerifyReceiptMppVerifyReceiptPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/mpp/verify/receipt"),
            headers=[param[str | None]("authorization", authorization), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PayableReceiptVerifyRequest | PayableReceiptVerifyRequestDict](body),
            decoder=json_decoder[Any],
            error_mapper=mpp_verify_receipt_mpp_verify_receipt_post_error_mapper,
            request_options=request_options,
        )

    def mpp_verify_rfc9421_mpp_verify_rfc9421_post(
        self,
        body: PayableRfc9421VerifyRequest | PayableRfc9421VerifyRequestDict,
        *,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, MppVerifyRfc9421MppVerifyRfc9421PostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/mpp/verify/rfc9421"),
            headers=[param[str | None]("authorization", authorization), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PayableRfc9421VerifyRequest | PayableRfc9421VerifyRequestDict](body),
            decoder=json_decoder[Any],
            error_mapper=mpp_verify_rfc9421_mpp_verify_rfc9421_post_error_mapper,
            request_options=request_options,
        )

    def options_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, OptionsMppProbeErrorBody]:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="OPTIONS",
            url_template=self._server.default("/mpp/probe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any] | None](body),
            decoder=json_decoder[Any],
            error_mapper=options_mpp_probe_error_mapper,
            request_options=request_options,
        )

    def patch_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, PatchMppProbeErrorBody]:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/mpp/probe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any] | None](body),
            decoder=json_decoder[Any],
            error_mapper=patch_mpp_probe_error_mapper,
            request_options=request_options,
        )

    def post_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, PostMppProbeErrorBody]:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/mpp/probe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any] | None](body),
            decoder=json_decoder[Any],
            error_mapper=post_mpp_probe_error_mapper,
            request_options=request_options,
        )

    def put_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, PutMppProbeErrorBody]:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/mpp/probe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any] | None](body),
            decoder=json_decoder[Any],
            error_mapper=put_mpp_probe_error_mapper,
            request_options=request_options,
        )


class AsyncMppWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def delete_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, DeleteMppProbeErrorBody]:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/mpp/probe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any] | None](body),
            decoder=async_json_decoder[Any],
            error_mapper=delete_mpp_probe_error_mapper,
            request_options=request_options,
        )

    async def get_mpp_sub_by_resource_id(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        authorization: str | None = None,
        idempotency_key: str | None = None,
        x_tenant_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, GetMppSubByResourceIdErrorBody]:
        """MPP subscription gate (API key auth).

        No proof → 402 + intent="subscription" challenge with periodCount/periodUnit. Credential present → verify
        authority tx → create MppSubscription → return subscriptionId.

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            idempotency_key: Value sent with the request.
            x_tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/mpp/sub/{resource_id}"),
            path_params=[param[str]("resource_id", resource_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("authorization", authorization),
                param[str | None]("Idempotency-Key", idempotency_key),
                param[str | None]("x-tenant-id", x_tenant_id),
            ],
            decoder=async_json_decoder[Any],
            error_mapper=get_mpp_sub_by_resource_id_error_mapper,
            request_options=request_options,
        )

    async def head_mpp_probe(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, HeadMppProbeErrorBody]:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="HEAD",
            url_template=self._server.default("/mpp/probe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=head_mpp_probe_error_mapper,
            request_options=request_options,
        )

    async def mpp_challenge_mpp_challenge_post(
        self,
        body: MppChallengeRequest | MppChallengeRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MppChallengeResponse, MppChallengeMppChallengePostErrorBody]:
        """Explicit challenge pre-fetch for MPP agents that want to obtain a challenge token before building their
        payment transaction.

        Returns the same challenge object that GET /mpp/{resource_id} returns in its 401 body, allowing agents to
        pipeline challenge fetch → pay → proof submission without the round-trip to the resource endpoint.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/mpp/challenge"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[MppChallengeRequest | MppChallengeRequestDict](body),
            decoder=async_json_decoder[MppChallengeResponse],
            error_mapper=mpp_challenge_mpp_challenge_post_error_mapper,
            request_options=request_options,
        )

    async def mpp_probe_mpp_probe_delete(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, MppProbeMppProbeDeleteErrorBody]:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/mpp/probe"),
            decoder=async_json_decoder[Any],
            error_mapper=mpp_probe_mpp_probe_delete_error_mapper,
            request_options=request_options,
        )

    async def mpp_resource_mpp_resource_id_get(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        authorization: str | None = None,
        x_tenant_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, MppResourceMppResourceIdGetErrorBody]:
        """IETF draft-httpauth-payment resource gate.

        No Authorization header → HTTP 401 + WWW-Authenticate: Payment challenge. Authorization: Payment → validate
        challenge echo → verify on-chain → HTTP 200.

        The x402 /protected/{resource_id} endpoint is completely unchanged.

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            x_tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/mpp/{resource_id}"),
            path_params=[param[str]("resource_id", resource_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("authorization", authorization), param[str | None]("x-tenant-id", x_tenant_id)],
            decoder=async_json_decoder[Any],
            error_mapper=mpp_resource_mpp_resource_id_get_error_mapper,
            request_options=request_options,
        )

    async def mpp_subscription_resource_mpp_sub_resource_id_post(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        authorization: str | None = None,
        idempotency_key: str | None = None,
        x_tenant_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, MppSubscriptionResourceMppSubResourceIdPostErrorBody]:
        """MPP subscription gate (API key auth).

        No proof → 402 + intent="subscription" challenge with periodCount/periodUnit. Credential present → verify
        authority tx → create MppSubscription → return subscriptionId.

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            idempotency_key: Value sent with the request.
            x_tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/mpp/sub/{resource_id}"),
            path_params=[param[str]("resource_id", resource_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("authorization", authorization),
                param[str | None]("Idempotency-Key", idempotency_key),
                param[str | None]("x-tenant-id", x_tenant_id),
            ],
            decoder=async_json_decoder[Any],
            error_mapper=mpp_subscription_resource_mpp_sub_resource_id_post_error_mapper,
            request_options=request_options,
        )

    async def mpp_verify_receipt_mpp_verify_receipt_post(
        self,
        body: PayableReceiptVerifyRequest | PayableReceiptVerifyRequestDict,
        *,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, MppVerifyReceiptMppVerifyReceiptPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/mpp/verify/receipt"),
            headers=[param[str | None]("authorization", authorization), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PayableReceiptVerifyRequest | PayableReceiptVerifyRequestDict](body),
            decoder=async_json_decoder[Any],
            error_mapper=mpp_verify_receipt_mpp_verify_receipt_post_error_mapper,
            request_options=request_options,
        )

    async def mpp_verify_rfc9421_mpp_verify_rfc9421_post(
        self,
        body: PayableRfc9421VerifyRequest | PayableRfc9421VerifyRequestDict,
        *,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, MppVerifyRfc9421MppVerifyRfc9421PostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/mpp/verify/rfc9421"),
            headers=[param[str | None]("authorization", authorization), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PayableRfc9421VerifyRequest | PayableRfc9421VerifyRequestDict](body),
            decoder=async_json_decoder[Any],
            error_mapper=mpp_verify_rfc9421_mpp_verify_rfc9421_post_error_mapper,
            request_options=request_options,
        )

    async def options_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, OptionsMppProbeErrorBody]:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="OPTIONS",
            url_template=self._server.default("/mpp/probe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any] | None](body),
            decoder=async_json_decoder[Any],
            error_mapper=options_mpp_probe_error_mapper,
            request_options=request_options,
        )

    async def patch_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, PatchMppProbeErrorBody]:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/mpp/probe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any] | None](body),
            decoder=async_json_decoder[Any],
            error_mapper=patch_mpp_probe_error_mapper,
            request_options=request_options,
        )

    async def post_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, PostMppProbeErrorBody]:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/mpp/probe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any] | None](body),
            decoder=async_json_decoder[Any],
            error_mapper=post_mpp_probe_error_mapper,
            request_options=request_options,
        )

    async def put_mpp_probe(
        self, *, body: dict[str, Any] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, PutMppProbeErrorBody]:
        """Discovery probe + operator-level paid resource.

        No Authorization header → 402 + WWW-Authenticate: Payment challenge. Authorization: Payment → verify on-chain →
        200 receipt.

        Payment goes to the AlgoVoi operator address (not a tenant). No DB session needed — facilitator verifies
        on-chain; receipt is logged.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/mpp/probe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any] | None](body),
            decoder=async_json_decoder[Any],
            error_mapper=put_mpp_probe_error_mapper,
            request_options=request_options,
        )
