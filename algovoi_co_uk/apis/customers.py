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
from ..errors.create_customer_endpoint_v1_customers_post_error import (
    CreateCustomerEndpointV1CustomersPostErrorBody,
    create_customer_endpoint_v1_customers_post_error_mapper,
)
from ..errors.list_customers_endpoint_v1_customers_get_error import (
    ListCustomersEndpointV1CustomersGetErrorBody,
    list_customers_endpoint_v1_customers_get_error_mapper,
)
from ..models.customer_create import CustomerCreate, CustomerCreateDict
from ..models.customer_response import CustomerResponse
from ..server.server import Server


class Customers:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = CustomersWithRawResponse(client, server)

    def create_customer_endpoint_v1_customers_post(
        self,
        body: CustomerCreate | CustomerCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CustomerResponse:
        """Send a ``POST`` request.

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
            self._with_raw_response.create_customer_endpoint_v1_customers_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def list_customers_endpoint_v1_customers_get(
        self,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[CustomerResponse]:
        """Send a ``GET`` request.

        Args:
            limit: Value sent with the request.
            offset: Value sent with the request.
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
            self._with_raw_response.list_customers_endpoint_v1_customers_get(
                limit=limit,
                offset=offset,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> CustomersWithRawResponse:
        return self._with_raw_response


class AsyncCustomers:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncCustomersWithRawResponse(client, server)

    async def create_customer_endpoint_v1_customers_post(
        self,
        body: CustomerCreate | CustomerCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CustomerResponse:
        """Send a ``POST`` request.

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
            await self._with_raw_response.create_customer_endpoint_v1_customers_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def list_customers_endpoint_v1_customers_get(
        self,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[CustomerResponse]:
        """Send a ``GET`` request.

        Args:
            limit: Value sent with the request.
            offset: Value sent with the request.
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
            await self._with_raw_response.list_customers_endpoint_v1_customers_get(
                limit=limit,
                offset=offset,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCustomersWithRawResponse:
        return self._with_raw_response


class CustomersWithRawResponse(BaseRawResponse[RawClient, Server]):
    def create_customer_endpoint_v1_customers_post(
        self,
        body: CustomerCreate | CustomerCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomerResponse, CreateCustomerEndpointV1CustomersPostErrorBody]:
        """Send a ``POST`` request.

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
            url_template=self._server.default("/v1/customers"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CustomerCreate | CustomerCreateDict](body),
            decoder=json_decoder[CustomerResponse],
            error_mapper=create_customer_endpoint_v1_customers_post_error_mapper,
            request_options=request_options,
        )

    def list_customers_endpoint_v1_customers_get(
        self,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[CustomerResponse], ListCustomersEndpointV1CustomersGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            limit: Value sent with the request.
            offset: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/customers"),
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[UUID | None]("tenant_id", tenant_id),
            ],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=json_decoder[list[CustomerResponse]],
            error_mapper=list_customers_endpoint_v1_customers_get_error_mapper,
            request_options=request_options,
        )


class AsyncCustomersWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def create_customer_endpoint_v1_customers_post(
        self,
        body: CustomerCreate | CustomerCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomerResponse, CreateCustomerEndpointV1CustomersPostErrorBody]:
        """Send a ``POST`` request.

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
            url_template=self._server.default("/v1/customers"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CustomerCreate | CustomerCreateDict](body),
            decoder=async_json_decoder[CustomerResponse],
            error_mapper=create_customer_endpoint_v1_customers_post_error_mapper,
            request_options=request_options,
        )

    async def list_customers_endpoint_v1_customers_get(
        self,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[CustomerResponse], ListCustomersEndpointV1CustomersGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            limit: Value sent with the request.
            offset: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/customers"),
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[UUID | None]("tenant_id", tenant_id),
            ],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[list[CustomerResponse]],
            error_mapper=list_customers_endpoint_v1_customers_get_error_mapper,
            request_options=request_options,
        )
