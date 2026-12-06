from __future__ import annotations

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
from ..errors.get_resource_resources_resource_id_get_error import (
    GetResourceResourcesResourceIdGetErrorBody,
    get_resource_resources_resource_id_get_error_mapper,
)
from ..models.resource_response import ResourceResponse
from ..server.server import Server


class Resources:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = ResourcesWithRawResponse(client, server)

    def get_resource_resources_resource_id_get(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ResourceResponse:
        """Send a ``GET`` request.

        Args:
            resource_id: Value sent with the request.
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
            self._with_raw_response.get_resource_resources_resource_id_get(
                resource_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ResourcesWithRawResponse:
        return self._with_raw_response


class AsyncResources:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncResourcesWithRawResponse(client, server)

    async def get_resource_resources_resource_id_get(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ResourceResponse:
        """Send a ``GET`` request.

        Args:
            resource_id: Value sent with the request.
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
            await self._with_raw_response.get_resource_resources_resource_id_get(
                resource_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncResourcesWithRawResponse:
        return self._with_raw_response


class ResourcesWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_resource_resources_resource_id_get(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ResourceResponse, GetResourceResourcesResourceIdGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/resources/{resource_id}"),
            path_params=[param[str]("resource_id", resource_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=json_decoder[ResourceResponse],
            error_mapper=get_resource_resources_resource_id_get_error_mapper,
            request_options=request_options,
        )


class AsyncResourcesWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_resource_resources_resource_id_get(
        self,
        resource_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ResourceResponse, GetResourceResourcesResourceIdGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            resource_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/resources/{resource_id}"),
            path_params=[param[str]("resource_id", resource_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[ResourceResponse],
            error_mapper=get_resource_resources_resource_id_get_error_mapper,
            request_options=request_options,
        )
