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
from ..errors.cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post_error import (
    CancelSubscriptionEndpointV1SubscriptionsSubscriptionIdCancelPostErrorBody,
    cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post_error_mapper,
)
from ..errors.create_subscription_endpoint_v1_subscriptions_post_error import (
    CreateSubscriptionEndpointV1SubscriptionsPostErrorBody,
    create_subscription_endpoint_v1_subscriptions_post_error_mapper,
)
from ..errors.get_subscription_endpoint_v1_subscriptions_subscription_id_get_error import (
    GetSubscriptionEndpointV1SubscriptionsSubscriptionIdGetErrorBody,
    get_subscription_endpoint_v1_subscriptions_subscription_id_get_error_mapper,
)
from ..errors.list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get_error import (
    ListSubscriptionInvoicesEndpointV1SubscriptionsSubscriptionIdInvoicesGetErrorBody,
    list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get_error_mapper,
)
from ..errors.list_subscriptions_endpoint_v1_subscriptions_get_error import (
    ListSubscriptionsEndpointV1SubscriptionsGetErrorBody,
    list_subscriptions_endpoint_v1_subscriptions_get_error_mapper,
)
from ..errors.pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post_error import (
    PauseSubscriptionEndpointV1SubscriptionsSubscriptionIdPausePostErrorBody,
    pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post_error_mapper,
)
from ..errors.resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post_error import (
    ResumeSubscriptionEndpointV1SubscriptionsSubscriptionIdResumePostErrorBody,
    resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post_error_mapper,
)
from ..errors.update_subscription_endpoint_v1_subscriptions_subscription_id_patch_error import (
    UpdateSubscriptionEndpointV1SubscriptionsSubscriptionIdPatchErrorBody,
    update_subscription_endpoint_v1_subscriptions_subscription_id_patch_error_mapper,
)
from ..models.cancel_subscription_body import CancelSubscriptionBody, CancelSubscriptionBodyDict
from ..models.subscription_create import SubscriptionCreate, SubscriptionCreateDict
from ..models.subscription_invoice_response import SubscriptionInvoiceResponse
from ..models.subscription_response import SubscriptionResponse
from ..models.subscription_update import SubscriptionUpdate, SubscriptionUpdateDict
from ..server.server import Server


class Subscriptions:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = SubscriptionsWithRawResponse(client, server)

    def cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post(
        self,
        subscription_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        body: CancelSubscriptionBody | CancelSubscriptionBodyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SubscriptionResponse:
        """Send a ``POST`` request.

        Args:
            subscription_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post(
                subscription_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                body=body,
                request_options=request_options,
            ),
        )

    def create_subscription_endpoint_v1_subscriptions_post(
        self,
        body: SubscriptionCreate | SubscriptionCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SubscriptionResponse:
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
            self._with_raw_response.create_subscription_endpoint_v1_subscriptions_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def get_subscription_endpoint_v1_subscriptions_subscription_id_get(
        self,
        subscription_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SubscriptionResponse:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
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
            self._with_raw_response.get_subscription_endpoint_v1_subscriptions_subscription_id_get(
                subscription_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get(
        self,
        subscription_id: UUID,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[SubscriptionInvoiceResponse]:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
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
            self._with_raw_response.list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get(
                subscription_id,
                limit=limit,
                offset=offset,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def list_subscriptions_endpoint_v1_subscriptions_get(
        self,
        *,
        status: str | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[SubscriptionResponse]:
        """Send a ``GET`` request.

        Args:
            status: Filter by status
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
            self._with_raw_response.list_subscriptions_endpoint_v1_subscriptions_get(
                status=status,
                limit=limit,
                offset=offset,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post(
        self,
        subscription_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SubscriptionResponse:
        """Send a ``POST`` request.

        Args:
            subscription_id: Value sent with the request.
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
            self._with_raw_response.pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post(
                subscription_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post(
        self,
        subscription_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SubscriptionResponse:
        """Send a ``POST`` request.

        Args:
            subscription_id: Value sent with the request.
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
            self._with_raw_response.resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post(
                subscription_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def update_subscription_endpoint_v1_subscriptions_subscription_id_patch(
        self,
        subscription_id: UUID,
        body: SubscriptionUpdate | SubscriptionUpdateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SubscriptionResponse:
        """Send a ``PATCH`` request.

        Args:
            subscription_id: Value sent with the request.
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
            self._with_raw_response.update_subscription_endpoint_v1_subscriptions_subscription_id_patch(
                subscription_id,
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> SubscriptionsWithRawResponse:
        return self._with_raw_response


class AsyncSubscriptions:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncSubscriptionsWithRawResponse(client, server)

    async def cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post(
        self,
        subscription_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        body: CancelSubscriptionBody | CancelSubscriptionBodyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SubscriptionResponse:
        """Send a ``POST`` request.

        Args:
            subscription_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post(
                subscription_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                body=body,
                request_options=request_options,
            ),
        )

    async def create_subscription_endpoint_v1_subscriptions_post(
        self,
        body: SubscriptionCreate | SubscriptionCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SubscriptionResponse:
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
            await self._with_raw_response.create_subscription_endpoint_v1_subscriptions_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def get_subscription_endpoint_v1_subscriptions_subscription_id_get(
        self,
        subscription_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SubscriptionResponse:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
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
            await self._with_raw_response.get_subscription_endpoint_v1_subscriptions_subscription_id_get(
                subscription_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get(
        self,
        subscription_id: UUID,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[SubscriptionInvoiceResponse]:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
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
            await self._with_raw_response.list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get(
                subscription_id,
                limit=limit,
                offset=offset,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def list_subscriptions_endpoint_v1_subscriptions_get(
        self,
        *,
        status: str | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[SubscriptionResponse]:
        """Send a ``GET`` request.

        Args:
            status: Filter by status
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
            await self._with_raw_response.list_subscriptions_endpoint_v1_subscriptions_get(
                status=status,
                limit=limit,
                offset=offset,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post(
        self,
        subscription_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SubscriptionResponse:
        """Send a ``POST`` request.

        Args:
            subscription_id: Value sent with the request.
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
            await self._with_raw_response.pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post(
                subscription_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post(
        self,
        subscription_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SubscriptionResponse:
        """Send a ``POST`` request.

        Args:
            subscription_id: Value sent with the request.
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
            await self._with_raw_response.resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post(
                subscription_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def update_subscription_endpoint_v1_subscriptions_subscription_id_patch(
        self,
        subscription_id: UUID,
        body: SubscriptionUpdate | SubscriptionUpdateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SubscriptionResponse:
        """Send a ``PATCH`` request.

        Args:
            subscription_id: Value sent with the request.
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
            await self._with_raw_response.update_subscription_endpoint_v1_subscriptions_subscription_id_patch(
                subscription_id,
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSubscriptionsWithRawResponse:
        return self._with_raw_response


class SubscriptionsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post(
        self,
        subscription_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        body: CancelSubscriptionBody | CancelSubscriptionBodyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriptionResponse, CancelSubscriptionEndpointV1SubscriptionsSubscriptionIdCancelPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            subscription_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/subscriptions/{subscription_id}/cancel"),
            path_params=[param[UUID]("subscription_id", subscription_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CancelSubscriptionBody | CancelSubscriptionBodyDict | None](body),
            decoder=json_decoder[SubscriptionResponse],
            error_mapper=cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post_error_mapper,
            request_options=request_options,
        )

    def create_subscription_endpoint_v1_subscriptions_post(
        self,
        body: SubscriptionCreate | SubscriptionCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriptionResponse, CreateSubscriptionEndpointV1SubscriptionsPostErrorBody]:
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
            url_template=self._server.default("/v1/subscriptions"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[SubscriptionCreate | SubscriptionCreateDict](body),
            decoder=json_decoder[SubscriptionResponse],
            error_mapper=create_subscription_endpoint_v1_subscriptions_post_error_mapper,
            request_options=request_options,
        )

    def get_subscription_endpoint_v1_subscriptions_subscription_id_get(
        self,
        subscription_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriptionResponse, GetSubscriptionEndpointV1SubscriptionsSubscriptionIdGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/subscriptions/{subscription_id}"),
            path_params=[param[UUID]("subscription_id", subscription_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=json_decoder[SubscriptionResponse],
            error_mapper=get_subscription_endpoint_v1_subscriptions_subscription_id_get_error_mapper,
            request_options=request_options,
        )

    def list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get(
        self,
        subscription_id: UUID,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[SubscriptionInvoiceResponse],
        ListSubscriptionInvoicesEndpointV1SubscriptionsSubscriptionIdInvoicesGetErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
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
            url_template=self._server.default("/v1/subscriptions/{subscription_id}/invoices"),
            path_params=[param[UUID]("subscription_id", subscription_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[UUID | None]("tenant_id", tenant_id),
            ],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=json_decoder[list[SubscriptionInvoiceResponse]],
            error_mapper=list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get_error_mapper,
            request_options=request_options,
        )

    def list_subscriptions_endpoint_v1_subscriptions_get(
        self,
        *,
        status: str | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[SubscriptionResponse], ListSubscriptionsEndpointV1SubscriptionsGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            status: Filter by status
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
            url_template=self._server.default("/v1/subscriptions"),
            query_params=[
                param[str | None]("status", status),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[UUID | None]("tenant_id", tenant_id),
            ],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=json_decoder[list[SubscriptionResponse]],
            error_mapper=list_subscriptions_endpoint_v1_subscriptions_get_error_mapper,
            request_options=request_options,
        )

    def pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post(
        self,
        subscription_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriptionResponse, PauseSubscriptionEndpointV1SubscriptionsSubscriptionIdPausePostErrorBody]:
        """Send a ``POST`` request.

        Args:
            subscription_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/subscriptions/{subscription_id}/pause"),
            path_params=[param[UUID]("subscription_id", subscription_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=json_decoder[SubscriptionResponse],
            error_mapper=pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post_error_mapper,
            request_options=request_options,
        )

    def resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post(
        self,
        subscription_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriptionResponse, ResumeSubscriptionEndpointV1SubscriptionsSubscriptionIdResumePostErrorBody]:
        """Send a ``POST`` request.

        Args:
            subscription_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/subscriptions/{subscription_id}/resume"),
            path_params=[param[UUID]("subscription_id", subscription_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=json_decoder[SubscriptionResponse],
            error_mapper=resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post_error_mapper,
            request_options=request_options,
        )

    def update_subscription_endpoint_v1_subscriptions_subscription_id_patch(
        self,
        subscription_id: UUID,
        body: SubscriptionUpdate | SubscriptionUpdateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriptionResponse, UpdateSubscriptionEndpointV1SubscriptionsSubscriptionIdPatchErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            subscription_id: Value sent with the request.
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/subscriptions/{subscription_id}"),
            path_params=[param[UUID]("subscription_id", subscription_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[SubscriptionUpdate | SubscriptionUpdateDict](body),
            decoder=json_decoder[SubscriptionResponse],
            error_mapper=update_subscription_endpoint_v1_subscriptions_subscription_id_patch_error_mapper,
            request_options=request_options,
        )


class AsyncSubscriptionsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post(
        self,
        subscription_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        body: CancelSubscriptionBody | CancelSubscriptionBodyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriptionResponse, CancelSubscriptionEndpointV1SubscriptionsSubscriptionIdCancelPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            subscription_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/subscriptions/{subscription_id}/cancel"),
            path_params=[param[UUID]("subscription_id", subscription_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CancelSubscriptionBody | CancelSubscriptionBodyDict | None](body),
            decoder=async_json_decoder[SubscriptionResponse],
            error_mapper=cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post_error_mapper,
            request_options=request_options,
        )

    async def create_subscription_endpoint_v1_subscriptions_post(
        self,
        body: SubscriptionCreate | SubscriptionCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriptionResponse, CreateSubscriptionEndpointV1SubscriptionsPostErrorBody]:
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
            url_template=self._server.default("/v1/subscriptions"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[SubscriptionCreate | SubscriptionCreateDict](body),
            decoder=async_json_decoder[SubscriptionResponse],
            error_mapper=create_subscription_endpoint_v1_subscriptions_post_error_mapper,
            request_options=request_options,
        )

    async def get_subscription_endpoint_v1_subscriptions_subscription_id_get(
        self,
        subscription_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriptionResponse, GetSubscriptionEndpointV1SubscriptionsSubscriptionIdGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/subscriptions/{subscription_id}"),
            path_params=[param[UUID]("subscription_id", subscription_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[SubscriptionResponse],
            error_mapper=get_subscription_endpoint_v1_subscriptions_subscription_id_get_error_mapper,
            request_options=request_options,
        )

    async def list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get(
        self,
        subscription_id: UUID,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[SubscriptionInvoiceResponse],
        ListSubscriptionInvoicesEndpointV1SubscriptionsSubscriptionIdInvoicesGetErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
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
            url_template=self._server.default("/v1/subscriptions/{subscription_id}/invoices"),
            path_params=[param[UUID]("subscription_id", subscription_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[UUID | None]("tenant_id", tenant_id),
            ],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[list[SubscriptionInvoiceResponse]],
            error_mapper=list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get_error_mapper,
            request_options=request_options,
        )

    async def list_subscriptions_endpoint_v1_subscriptions_get(
        self,
        *,
        status: str | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[SubscriptionResponse], ListSubscriptionsEndpointV1SubscriptionsGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            status: Filter by status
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
            url_template=self._server.default("/v1/subscriptions"),
            query_params=[
                param[str | None]("status", status),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[UUID | None]("tenant_id", tenant_id),
            ],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[list[SubscriptionResponse]],
            error_mapper=list_subscriptions_endpoint_v1_subscriptions_get_error_mapper,
            request_options=request_options,
        )

    async def pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post(
        self,
        subscription_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriptionResponse, PauseSubscriptionEndpointV1SubscriptionsSubscriptionIdPausePostErrorBody]:
        """Send a ``POST`` request.

        Args:
            subscription_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/subscriptions/{subscription_id}/pause"),
            path_params=[param[UUID]("subscription_id", subscription_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_json_decoder[SubscriptionResponse],
            error_mapper=pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post_error_mapper,
            request_options=request_options,
        )

    async def resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post(
        self,
        subscription_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriptionResponse, ResumeSubscriptionEndpointV1SubscriptionsSubscriptionIdResumePostErrorBody]:
        """Send a ``POST`` request.

        Args:
            subscription_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/subscriptions/{subscription_id}/resume"),
            path_params=[param[UUID]("subscription_id", subscription_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_json_decoder[SubscriptionResponse],
            error_mapper=resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post_error_mapper,
            request_options=request_options,
        )

    async def update_subscription_endpoint_v1_subscriptions_subscription_id_patch(
        self,
        subscription_id: UUID,
        body: SubscriptionUpdate | SubscriptionUpdateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriptionResponse, UpdateSubscriptionEndpointV1SubscriptionsSubscriptionIdPatchErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            subscription_id: Value sent with the request.
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/subscriptions/{subscription_id}"),
            path_params=[param[UUID]("subscription_id", subscription_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[SubscriptionUpdate | SubscriptionUpdateDict](body),
            decoder=async_json_decoder[SubscriptionResponse],
            error_mapper=update_subscription_endpoint_v1_subscriptions_subscription_id_patch_error_mapper,
            request_options=request_options,
        )
