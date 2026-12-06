from __future__ import annotations

from typing import Any
from uuid import UUID

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_protected_resource_protected_resource_id_get_error import (
    GetProtectedResourceProtectedResourceIdGetErrorBody,
    get_protected_resource_protected_resource_id_get_error_mapper,
)
from ..server.server import Server


class X402Protected:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = X402ProtectedWithRawResponse(client, server)

    def get_protected_resource_protected_resource_id_get(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        x_payment: str | None = None,
        payment_signature: str | None = None,
        x_atb_credential: str | None = None,
        x_atb_zk_credential: str | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """x402-compliant protected resource endpoint.

        Accepts payment proof via either header (compatible with both specs):
        - X-PAYMENT (gateway spec)
        - PAYMENT-SIGNATURE (coinbase/x402 spec, used by AlgoVoi extension)

        - No payment header → HTTP 402 + PAYMENT-REQUIRED header
        - Payment header → verify on-chain → HTTP 200 + body

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_payment: Value sent with the request.
            payment_signature: Value sent with the request.
            x_atb_credential: Value sent with the request.
            x_atb_zk_credential: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error Payment Required ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.get_protected_resource_protected_resource_id_get(
                resource_id,
                tenant_id=tenant_id,
                x_payment=x_payment,
                payment_signature=payment_signature,
                x_atb_credential=x_atb_credential,
                x_atb_zk_credential=x_atb_zk_credential,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> X402ProtectedWithRawResponse:
        return self._with_raw_response


class AsyncX402Protected:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncX402ProtectedWithRawResponse(client, server)

    async def get_protected_resource_protected_resource_id_get(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        x_payment: str | None = None,
        payment_signature: str | None = None,
        x_atb_credential: str | None = None,
        x_atb_zk_credential: str | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """x402-compliant protected resource endpoint.

        Accepts payment proof via either header (compatible with both specs):
        - X-PAYMENT (gateway spec)
        - PAYMENT-SIGNATURE (coinbase/x402 spec, used by AlgoVoi extension)

        - No payment header → HTTP 402 + PAYMENT-REQUIRED header
        - Payment header → verify on-chain → HTTP 200 + body

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_payment: Value sent with the request.
            payment_signature: Value sent with the request.
            x_atb_credential: Value sent with the request.
            x_atb_zk_credential: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error Payment Required ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_protected_resource_protected_resource_id_get(
                resource_id,
                tenant_id=tenant_id,
                x_payment=x_payment,
                payment_signature=payment_signature,
                x_atb_credential=x_atb_credential,
                x_atb_zk_credential=x_atb_zk_credential,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncX402ProtectedWithRawResponse:
        return self._with_raw_response


class X402ProtectedWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_protected_resource_protected_resource_id_get(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        x_payment: str | None = None,
        payment_signature: str | None = None,
        x_atb_credential: str | None = None,
        x_atb_zk_credential: str | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, GetProtectedResourceProtectedResourceIdGetErrorBody]:
        """x402-compliant protected resource endpoint.

        Accepts payment proof via either header (compatible with both specs):
        - X-PAYMENT (gateway spec)
        - PAYMENT-SIGNATURE (coinbase/x402 spec, used by AlgoVoi extension)

        - No payment header → HTTP 402 + PAYMENT-REQUIRED header
        - Payment header → verify on-chain → HTTP 200 + body

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_payment: Value sent with the request.
            payment_signature: Value sent with the request.
            x_atb_credential: Value sent with the request.
            x_atb_zk_credential: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/protected/{resource_id}"),
            path_params=[param[str]("resource_id", resource_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-payment", x_payment),
                param[str | None]("PAYMENT-SIGNATURE", payment_signature),
                param[str | None]("X-ATB-Credential", x_atb_credential),
                param[str | None]("X-ATB-ZK-Credential", x_atb_zk_credential),
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
            ],
            decoder=json_decoder[Any],
            error_mapper=get_protected_resource_protected_resource_id_get_error_mapper,
            request_options=request_options,
        )


class AsyncX402ProtectedWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_protected_resource_protected_resource_id_get(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        x_payment: str | None = None,
        payment_signature: str | None = None,
        x_atb_credential: str | None = None,
        x_atb_zk_credential: str | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, GetProtectedResourceProtectedResourceIdGetErrorBody]:
        """x402-compliant protected resource endpoint.

        Accepts payment proof via either header (compatible with both specs):
        - X-PAYMENT (gateway spec)
        - PAYMENT-SIGNATURE (coinbase/x402 spec, used by AlgoVoi extension)

        - No payment header → HTTP 402 + PAYMENT-REQUIRED header
        - Payment header → verify on-chain → HTTP 200 + body

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_payment: Value sent with the request.
            payment_signature: Value sent with the request.
            x_atb_credential: Value sent with the request.
            x_atb_zk_credential: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/protected/{resource_id}"),
            path_params=[param[str]("resource_id", resource_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-payment", x_payment),
                param[str | None]("PAYMENT-SIGNATURE", payment_signature),
                param[str | None]("X-ATB-Credential", x_atb_credential),
                param[str | None]("X-ATB-ZK-Credential", x_atb_zk_credential),
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
            ],
            decoder=async_json_decoder[Any],
            error_mapper=get_protected_resource_protected_resource_id_get_error_mapper,
            request_options=request_options,
        )
