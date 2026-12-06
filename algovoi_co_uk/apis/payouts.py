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
from ..errors.create_payout_v1_payouts_post_error import (
    CreatePayoutV1PayoutsPostErrorBody,
    create_payout_v1_payouts_post_error_mapper,
)
from ..models.payout_create import PayoutCreate, PayoutCreateDict
from ..models.payout_create_response import PayoutCreateResponse
from ..server.server import Server


class Payouts:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = PayoutsWithRawResponse(client, server)

    def create_payout_v1_payouts_post(
        self,
        body: PayoutCreate | PayoutCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PayoutCreateResponse:
        """Initiate an on-chain transfer from the tenant's custodial balance.

        Idempotent on ``reference``: submitting the same reference twice returns the original payout_id + tx_id without
        re-broadcasting to the chain.

        Supported networks (MVP): algorand_mainnet, voi_mainnet (USDC / aUSDC). currency must be USD (USDC peg assumed
        1:1).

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
            self._with_raw_response.create_payout_v1_payouts_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> PayoutsWithRawResponse:
        return self._with_raw_response


class AsyncPayouts:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncPayoutsWithRawResponse(client, server)

    async def create_payout_v1_payouts_post(
        self,
        body: PayoutCreate | PayoutCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PayoutCreateResponse:
        """Initiate an on-chain transfer from the tenant's custodial balance.

        Idempotent on ``reference``: submitting the same reference twice returns the original payout_id + tx_id without
        re-broadcasting to the chain.

        Supported networks (MVP): algorand_mainnet, voi_mainnet (USDC / aUSDC). currency must be USD (USDC peg assumed
        1:1).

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
            await self._with_raw_response.create_payout_v1_payouts_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPayoutsWithRawResponse:
        return self._with_raw_response


class PayoutsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def create_payout_v1_payouts_post(
        self,
        body: PayoutCreate | PayoutCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PayoutCreateResponse, CreatePayoutV1PayoutsPostErrorBody]:
        """Initiate an on-chain transfer from the tenant's custodial balance.

        Idempotent on ``reference``: submitting the same reference twice returns the original payout_id + tx_id without
        re-broadcasting to the chain.

        Supported networks (MVP): algorand_mainnet, voi_mainnet (USDC / aUSDC). currency must be USD (USDC peg assumed
        1:1).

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
            url_template=self._server.default("/v1/payouts"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PayoutCreate | PayoutCreateDict](body),
            decoder=json_decoder[PayoutCreateResponse],
            error_mapper=create_payout_v1_payouts_post_error_mapper,
            request_options=request_options,
        )


class AsyncPayoutsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def create_payout_v1_payouts_post(
        self,
        body: PayoutCreate | PayoutCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PayoutCreateResponse, CreatePayoutV1PayoutsPostErrorBody]:
        """Initiate an on-chain transfer from the tenant's custodial balance.

        Idempotent on ``reference``: submitting the same reference twice returns the original payout_id + tx_id without
        re-broadcasting to the chain.

        Supported networks (MVP): algorand_mainnet, voi_mainnet (USDC / aUSDC). currency must be USD (USDC peg assumed
        1:1).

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
            url_template=self._server.default("/v1/payouts"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PayoutCreate | PayoutCreateDict](body),
            decoder=async_json_decoder[PayoutCreateResponse],
            error_mapper=create_payout_v1_payouts_post_error_mapper,
            request_options=request_options,
        )
