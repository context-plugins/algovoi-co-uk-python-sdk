from __future__ import annotations

from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.challenge_x402_challenge_post_error import (
    ChallengeX402ChallengePostErrorBody,
    challenge_x402_challenge_post_error_mapper,
)
from ..errors.verify_x402_verify_post_error import VerifyX402VerifyPostErrorBody, verify_x402_verify_post_error_mapper
from ..models.challenge_request_algo_voi_gateway_x402_api import (
    ChallengeRequestAlgoVoiGatewayX402Api,
    ChallengeRequestAlgoVoiGatewayX402ApiDict,
)
from ..models.challenge_response_algo_voi_gateway_x402_api import ChallengeResponseAlgoVoiGatewayX402Api
from ..models.verify_request_algo_voi_gateway_x402_api import (
    VerifyRequestAlgoVoiGatewayX402Api,
    VerifyRequestAlgoVoiGatewayX402ApiDict,
)
from ..models.verify_response_algo_voi_gateway_x402_api import VerifyResponseAlgoVoiGatewayX402Api
from ..server.server import Server


class X402:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = X402WithRawResponse(client, server)

    def challenge_x402_challenge_post(
        self,
        body: ChallengeRequestAlgoVoiGatewayX402Api | ChallengeRequestAlgoVoiGatewayX402ApiDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ChallengeResponseAlgoVoiGatewayX402Api:
        """Return payment instructions using per-resource price/network and per-tenant payout address.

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
            self._with_raw_response.challenge_x402_challenge_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def verify_x402_verify_post(
        self,
        body: VerifyRequestAlgoVoiGatewayX402Api | VerifyRequestAlgoVoiGatewayX402ApiDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> VerifyResponseAlgoVoiGatewayX402Api:
        """Submit tx_id for verification using per-tenant payout address as expected receiver.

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
            self._with_raw_response.verify_x402_verify_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> X402WithRawResponse:
        return self._with_raw_response


class AsyncX402:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncX402WithRawResponse(client, server)

    async def challenge_x402_challenge_post(
        self,
        body: ChallengeRequestAlgoVoiGatewayX402Api | ChallengeRequestAlgoVoiGatewayX402ApiDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ChallengeResponseAlgoVoiGatewayX402Api:
        """Return payment instructions using per-resource price/network and per-tenant payout address.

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
            await self._with_raw_response.challenge_x402_challenge_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def verify_x402_verify_post(
        self,
        body: VerifyRequestAlgoVoiGatewayX402Api | VerifyRequestAlgoVoiGatewayX402ApiDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> VerifyResponseAlgoVoiGatewayX402Api:
        """Submit tx_id for verification using per-tenant payout address as expected receiver.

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
            await self._with_raw_response.verify_x402_verify_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncX402WithRawResponse:
        return self._with_raw_response


class X402WithRawResponse(BaseRawResponse[RawClient, Server]):
    def challenge_x402_challenge_post(
        self,
        body: ChallengeRequestAlgoVoiGatewayX402Api | ChallengeRequestAlgoVoiGatewayX402ApiDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ChallengeResponseAlgoVoiGatewayX402Api, ChallengeX402ChallengePostErrorBody]:
        """Return payment instructions using per-resource price/network and per-tenant payout address.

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
            url_template=self._server.default("/x402/challenge"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ChallengeRequestAlgoVoiGatewayX402Api | ChallengeRequestAlgoVoiGatewayX402ApiDict](body),
            decoder=json_decoder[ChallengeResponseAlgoVoiGatewayX402Api],
            error_mapper=challenge_x402_challenge_post_error_mapper,
            request_options=request_options,
        )

    def verify_x402_verify_post(
        self,
        body: VerifyRequestAlgoVoiGatewayX402Api | VerifyRequestAlgoVoiGatewayX402ApiDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[VerifyResponseAlgoVoiGatewayX402Api, VerifyX402VerifyPostErrorBody]:
        """Submit tx_id for verification using per-tenant payout address as expected receiver.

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
            url_template=self._server.default("/x402/verify"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[VerifyRequestAlgoVoiGatewayX402Api | VerifyRequestAlgoVoiGatewayX402ApiDict](body),
            decoder=json_decoder[VerifyResponseAlgoVoiGatewayX402Api],
            error_mapper=verify_x402_verify_post_error_mapper,
            request_options=request_options,
        )


class AsyncX402WithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def challenge_x402_challenge_post(
        self,
        body: ChallengeRequestAlgoVoiGatewayX402Api | ChallengeRequestAlgoVoiGatewayX402ApiDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ChallengeResponseAlgoVoiGatewayX402Api, ChallengeX402ChallengePostErrorBody]:
        """Return payment instructions using per-resource price/network and per-tenant payout address.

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
            url_template=self._server.default("/x402/challenge"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ChallengeRequestAlgoVoiGatewayX402Api | ChallengeRequestAlgoVoiGatewayX402ApiDict](body),
            decoder=async_json_decoder[ChallengeResponseAlgoVoiGatewayX402Api],
            error_mapper=challenge_x402_challenge_post_error_mapper,
            request_options=request_options,
        )

    async def verify_x402_verify_post(
        self,
        body: VerifyRequestAlgoVoiGatewayX402Api | VerifyRequestAlgoVoiGatewayX402ApiDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[VerifyResponseAlgoVoiGatewayX402Api, VerifyX402VerifyPostErrorBody]:
        """Submit tx_id for verification using per-tenant payout address as expected receiver.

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
            url_template=self._server.default("/x402/verify"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[VerifyRequestAlgoVoiGatewayX402Api | VerifyRequestAlgoVoiGatewayX402ApiDict](body),
            decoder=async_json_decoder[VerifyResponseAlgoVoiGatewayX402Api],
            error_mapper=verify_x402_verify_post_error_mapper,
            request_options=request_options,
        )
