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
from ..errors.create_dynamic_payment_link_v1_payment_links_post_error import (
    CreateDynamicPaymentLinkV1PaymentLinksPostErrorBody,
    create_dynamic_payment_link_v1_payment_links_post_error_mapper,
)
from ..models.dynamic_payment_link_create import DynamicPaymentLinkCreate, DynamicPaymentLinkCreateDict
from ..models.dynamic_payment_link_response import DynamicPaymentLinkResponse
from ..server.server import Server


class PaymentLinks:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = PaymentLinksWithRawResponse(client, server)

    def create_dynamic_payment_link_v1_payment_links_post(
        self,
        body: DynamicPaymentLinkCreate | DynamicPaymentLinkCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DynamicPaymentLinkResponse:
        """Create a hosted checkout link for a specific fiat amount. The amount is converted to stablecoin (USDC /
        aUSDC) or native crypto using the tenant's configured network and the live FX rate. The returned
        ``checkout_url`` can be sent directly to the buyer.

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
            self._with_raw_response.create_dynamic_payment_link_v1_payment_links_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> PaymentLinksWithRawResponse:
        return self._with_raw_response


class AsyncPaymentLinks:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncPaymentLinksWithRawResponse(client, server)

    async def create_dynamic_payment_link_v1_payment_links_post(
        self,
        body: DynamicPaymentLinkCreate | DynamicPaymentLinkCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DynamicPaymentLinkResponse:
        """Create a hosted checkout link for a specific fiat amount. The amount is converted to stablecoin (USDC /
        aUSDC) or native crypto using the tenant's configured network and the live FX rate. The returned
        ``checkout_url`` can be sent directly to the buyer.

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
            await self._with_raw_response.create_dynamic_payment_link_v1_payment_links_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPaymentLinksWithRawResponse:
        return self._with_raw_response


class PaymentLinksWithRawResponse(BaseRawResponse[RawClient, Server]):
    def create_dynamic_payment_link_v1_payment_links_post(
        self,
        body: DynamicPaymentLinkCreate | DynamicPaymentLinkCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DynamicPaymentLinkResponse, CreateDynamicPaymentLinkV1PaymentLinksPostErrorBody]:
        """Create a hosted checkout link for a specific fiat amount. The amount is converted to stablecoin (USDC /
        aUSDC) or native crypto using the tenant's configured network and the live FX rate. The returned
        ``checkout_url`` can be sent directly to the buyer.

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
            url_template=self._server.default("/v1/payment-links"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[DynamicPaymentLinkCreate | DynamicPaymentLinkCreateDict](body),
            decoder=json_decoder[DynamicPaymentLinkResponse],
            error_mapper=create_dynamic_payment_link_v1_payment_links_post_error_mapper,
            request_options=request_options,
        )


class AsyncPaymentLinksWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def create_dynamic_payment_link_v1_payment_links_post(
        self,
        body: DynamicPaymentLinkCreate | DynamicPaymentLinkCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DynamicPaymentLinkResponse, CreateDynamicPaymentLinkV1PaymentLinksPostErrorBody]:
        """Create a hosted checkout link for a specific fiat amount. The amount is converted to stablecoin (USDC /
        aUSDC) or native crypto using the tenant's configured network and the live FX rate. The returned
        ``checkout_url`` can be sent directly to the buyer.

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
            url_template=self._server.default("/v1/payment-links"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[DynamicPaymentLinkCreate | DynamicPaymentLinkCreateDict](body),
            decoder=async_json_decoder[DynamicPaymentLinkResponse],
            error_mapper=create_dynamic_payment_link_v1_payment_links_post_error_mapper,
            request_options=request_options,
        )
