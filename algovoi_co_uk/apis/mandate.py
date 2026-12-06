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
from ..errors.mandate_pay_mandate_pay_post_error import (
    MandatePayMandatePayPostErrorBody,
    mandate_pay_mandate_pay_post_error_mapper,
)
from ..models.mandate_pay_request import MandatePayRequest, MandatePayRequestDict
from ..models.mandate_pay_response import MandatePayResponse
from ..server.server import Server


class Mandate:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = MandateWithRawResponse(client, server)

    def mandate_pay_mandate_pay_post(
        self,
        body: MandatePayRequest | MandatePayRequestDict,
        *,
        tenant_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MandatePayResponse:
        """Pay for a resource using a mandate JWT.

        The mandate JWT is passed as a standard HTTP Bearer token. No X-Tenant-Id header is required — mandate tokens
        are cross-tenant.

        On success, the mandate's balance_minor is debited and an on-chain transfer from AlgoVoi's hot wallet to the
        merchant is executed. The response contains a signed access_token granting access to the resource.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.mandate_pay_mandate_pay_post(
                body, tenant_id=tenant_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> MandateWithRawResponse:
        return self._with_raw_response


class AsyncMandate:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncMandateWithRawResponse(client, server)

    async def mandate_pay_mandate_pay_post(
        self,
        body: MandatePayRequest | MandatePayRequestDict,
        *,
        tenant_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MandatePayResponse:
        """Pay for a resource using a mandate JWT.

        The mandate JWT is passed as a standard HTTP Bearer token. No X-Tenant-Id header is required — mandate tokens
        are cross-tenant.

        On success, the mandate's balance_minor is debited and an on-chain transfer from AlgoVoi's hot wallet to the
        merchant is executed. The response contains a signed access_token granting access to the resource.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.mandate_pay_mandate_pay_post(
                body, tenant_id=tenant_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMandateWithRawResponse:
        return self._with_raw_response


class MandateWithRawResponse(BaseRawResponse[RawClient, Server]):
    def mandate_pay_mandate_pay_post(
        self,
        body: MandatePayRequest | MandatePayRequestDict,
        *,
        tenant_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MandatePayResponse, MandatePayMandatePayPostErrorBody]:
        """Pay for a resource using a mandate JWT.

        The mandate JWT is passed as a standard HTTP Bearer token. No X-Tenant-Id header is required — mandate tokens
        are cross-tenant.

        On success, the mandate's balance_minor is debited and an on-chain transfer from AlgoVoi's hot wallet to the
        merchant is executed. The response contains a signed access_token granting access to the resource.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/mandate/pay"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MandatePayRequest | MandatePayRequestDict](body),
            decoder=json_decoder[MandatePayResponse],
            error_mapper=mandate_pay_mandate_pay_post_error_mapper,
            request_options=request_options,
        )


class AsyncMandateWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def mandate_pay_mandate_pay_post(
        self,
        body: MandatePayRequest | MandatePayRequestDict,
        *,
        tenant_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MandatePayResponse, MandatePayMandatePayPostErrorBody]:
        """Pay for a resource using a mandate JWT.

        The mandate JWT is passed as a standard HTTP Bearer token. No X-Tenant-Id header is required — mandate tokens
        are cross-tenant.

        On success, the mandate's balance_minor is debited and an on-chain transfer from AlgoVoi's hot wallet to the
        merchant is executed. The response contains a signed access_token granting access to the resource.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/mandate/pay"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MandatePayRequest | MandatePayRequestDict](body),
            decoder=async_json_decoder[MandatePayResponse],
            error_mapper=mandate_pay_mandate_pay_post_error_mapper,
            request_options=request_options,
        )
