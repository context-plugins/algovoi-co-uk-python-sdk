from __future__ import annotations

from typing import Any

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
from ..errors.public_resource_r_tenant_short_id_resource_id_get_error import (
    PublicResourceRTenantShortIdResourceIdGetErrorBody,
    public_resource_r_tenant_short_id_resource_id_get_error_mapper,
)
from ..server.server import Server


class PublicResource:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = PublicResourceWithRawResponse(client, server)

    def public_resource_r_tenant_short_id_resource_id_get(
        self,
        tenant_short_id: str,
        resource_id: str,
        *,
        x_payment: str | None = None,
        payment_signature: str | None = None,
        x_atb_credential: str | None = None,
        x_atb_zk_credential: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Public, tenant-scoped x402 resource endpoint. See module docstring.

        Args:
            tenant_short_id: Value sent with the request.
            resource_id: Value sent with the request.
            x_payment: Value sent with the request.
            payment_signature: Value sent with the request.
            x_atb_credential: Value sent with the request.
            x_atb_zk_credential: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error Payment Required Resource not found ``error`` is ``HttpValidationError |
                RawError``."""
        return unwrap(
            self._with_raw_response.public_resource_r_tenant_short_id_resource_id_get(
                tenant_short_id,
                resource_id,
                x_payment=x_payment,
                payment_signature=payment_signature,
                x_atb_credential=x_atb_credential,
                x_atb_zk_credential=x_atb_zk_credential,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> PublicResourceWithRawResponse:
        return self._with_raw_response


class AsyncPublicResource:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncPublicResourceWithRawResponse(client, server)

    async def public_resource_r_tenant_short_id_resource_id_get(
        self,
        tenant_short_id: str,
        resource_id: str,
        *,
        x_payment: str | None = None,
        payment_signature: str | None = None,
        x_atb_credential: str | None = None,
        x_atb_zk_credential: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Public, tenant-scoped x402 resource endpoint. See module docstring.

        Args:
            tenant_short_id: Value sent with the request.
            resource_id: Value sent with the request.
            x_payment: Value sent with the request.
            payment_signature: Value sent with the request.
            x_atb_credential: Value sent with the request.
            x_atb_zk_credential: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error Payment Required Resource not found ``error`` is ``HttpValidationError |
                RawError``."""
        return unwrap(
            await self._with_raw_response.public_resource_r_tenant_short_id_resource_id_get(
                tenant_short_id,
                resource_id,
                x_payment=x_payment,
                payment_signature=payment_signature,
                x_atb_credential=x_atb_credential,
                x_atb_zk_credential=x_atb_zk_credential,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPublicResourceWithRawResponse:
        return self._with_raw_response


class PublicResourceWithRawResponse(BaseRawResponse[RawClient, Server]):
    def public_resource_r_tenant_short_id_resource_id_get(
        self,
        tenant_short_id: str,
        resource_id: str,
        *,
        x_payment: str | None = None,
        payment_signature: str | None = None,
        x_atb_credential: str | None = None,
        x_atb_zk_credential: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, PublicResourceRTenantShortIdResourceIdGetErrorBody]:
        """Public, tenant-scoped x402 resource endpoint. See module docstring.

        Args:
            tenant_short_id: Value sent with the request.
            resource_id: Value sent with the request.
            x_payment: Value sent with the request.
            payment_signature: Value sent with the request.
            x_atb_credential: Value sent with the request.
            x_atb_zk_credential: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/r/{tenant_short_id}/{resource_id}"),
            path_params=[param[str]("tenant_short_id", tenant_short_id), param[str]("resource_id", resource_id)],
            headers=[
                param[str | None]("X-PAYMENT", x_payment),
                param[str | None]("PAYMENT-SIGNATURE", payment_signature),
                param[str | None]("X-ATB-Credential", x_atb_credential),
                param[str | None]("X-ATB-ZK-Credential", x_atb_zk_credential),
            ],
            decoder=json_decoder[Any],
            error_mapper=public_resource_r_tenant_short_id_resource_id_get_error_mapper,
            request_options=request_options,
        )


class AsyncPublicResourceWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def public_resource_r_tenant_short_id_resource_id_get(
        self,
        tenant_short_id: str,
        resource_id: str,
        *,
        x_payment: str | None = None,
        payment_signature: str | None = None,
        x_atb_credential: str | None = None,
        x_atb_zk_credential: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, PublicResourceRTenantShortIdResourceIdGetErrorBody]:
        """Public, tenant-scoped x402 resource endpoint. See module docstring.

        Args:
            tenant_short_id: Value sent with the request.
            resource_id: Value sent with the request.
            x_payment: Value sent with the request.
            payment_signature: Value sent with the request.
            x_atb_credential: Value sent with the request.
            x_atb_zk_credential: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/r/{tenant_short_id}/{resource_id}"),
            path_params=[param[str]("tenant_short_id", tenant_short_id), param[str]("resource_id", resource_id)],
            headers=[
                param[str | None]("X-PAYMENT", x_payment),
                param[str | None]("PAYMENT-SIGNATURE", payment_signature),
                param[str | None]("X-ATB-Credential", x_atb_credential),
                param[str | None]("X-ATB-ZK-Credential", x_atb_zk_credential),
            ],
            decoder=async_json_decoder[Any],
            error_mapper=public_resource_r_tenant_short_id_resource_id_get_error_mapper,
            request_options=request_options,
        )
