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
from ..errors.challenge_endpoint_v1_recurr_auth_challenge_post_error import (
    ChallengeEndpointV1RecurrAuthChallengePostErrorBody,
    challenge_endpoint_v1_recurr_auth_challenge_post_error_mapper,
)
from ..errors.my_invoices_v1_recurr_me_invoices_get_error import (
    MyInvoicesV1RecurrMeInvoicesGetErrorBody,
    my_invoices_v1_recurr_me_invoices_get_error_mapper,
)
from ..errors.my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post_error import (
    MySubscriptionCancelV1RecurrMeSubscriptionsSubscriptionIdCancelPostErrorBody,
    my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post_error_mapper,
)
from ..errors.my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get_error import (
    MySubscriptionDetailV1RecurrMeSubscriptionsSubscriptionIdGetErrorBody,
    my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get_error_mapper,
)
from ..errors.my_subscriptions_v1_recurr_me_subscriptions_get_error import (
    MySubscriptionsV1RecurrMeSubscriptionsGetErrorBody,
    my_subscriptions_v1_recurr_me_subscriptions_get_error_mapper,
)
from ..errors.verify_endpoint_v1_recurr_auth_verify_post_error import (
    VerifyEndpointV1RecurrAuthVerifyPostErrorBody,
    verify_endpoint_v1_recurr_auth_verify_post_error_mapper,
)
from ..models.challenge_request import ChallengeRequest, ChallengeRequestDict
from ..models.challenge_response import ChallengeResponse
from ..models.subscription_invoice_response import SubscriptionInvoiceResponse
from ..models.subscription_response import SubscriptionResponse
from ..models.verify_request import VerifyRequest, VerifyRequestDict
from ..models.verify_response import VerifyResponse
from ..server.server import Server


class Recurr:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = RecurrWithRawResponse(client, server)

    def challenge_endpoint_v1_recurr_auth_challenge_post(
        self, body: ChallengeRequest | ChallengeRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ChallengeResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.challenge_endpoint_v1_recurr_auth_challenge_post(
                body, request_options=request_options
            ),
        )

    def my_invoices_v1_recurr_me_invoices_get(
        self,
        *,
        subscription_id: UUID | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[SubscriptionInvoiceResponse]:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.my_invoices_v1_recurr_me_invoices_get(
                subscription_id=subscription_id,
                limit=limit,
                offset=offset,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post(
        self,
        subscription_id: UUID,
        *,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SubscriptionResponse:
        """Send a ``POST`` request.

        Args:
            subscription_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post(
                subscription_id, authorization=authorization, request_options=request_options
            ),
        )

    def my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get(
        self,
        subscription_id: UUID,
        *,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SubscriptionResponse:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get(
                subscription_id, authorization=authorization, request_options=request_options
            ),
        )

    def my_subscriptions_v1_recurr_me_subscriptions_get(
        self,
        *,
        status: str | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[SubscriptionResponse]:
        """Cross-tenant. Returns every subscription where the wallet matches a customer row, regardless of which tenant
        owns that subscription.

        Args:
            status: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.my_subscriptions_v1_recurr_me_subscriptions_get(
                status=status, limit=limit, offset=offset, authorization=authorization, request_options=request_options
            ),
        )

    def verify_endpoint_v1_recurr_auth_verify_post(
        self, body: VerifyRequest | VerifyRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> VerifyResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.verify_endpoint_v1_recurr_auth_verify_post(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> RecurrWithRawResponse:
        return self._with_raw_response


class AsyncRecurr:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncRecurrWithRawResponse(client, server)

    async def challenge_endpoint_v1_recurr_auth_challenge_post(
        self, body: ChallengeRequest | ChallengeRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ChallengeResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.challenge_endpoint_v1_recurr_auth_challenge_post(
                body, request_options=request_options
            ),
        )

    async def my_invoices_v1_recurr_me_invoices_get(
        self,
        *,
        subscription_id: UUID | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[SubscriptionInvoiceResponse]:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.my_invoices_v1_recurr_me_invoices_get(
                subscription_id=subscription_id,
                limit=limit,
                offset=offset,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post(
        self,
        subscription_id: UUID,
        *,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SubscriptionResponse:
        """Send a ``POST`` request.

        Args:
            subscription_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post(
                subscription_id, authorization=authorization, request_options=request_options
            ),
        )

    async def my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get(
        self,
        subscription_id: UUID,
        *,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SubscriptionResponse:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get(
                subscription_id, authorization=authorization, request_options=request_options
            ),
        )

    async def my_subscriptions_v1_recurr_me_subscriptions_get(
        self,
        *,
        status: str | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[SubscriptionResponse]:
        """Cross-tenant. Returns every subscription where the wallet matches a customer row, regardless of which tenant
        owns that subscription.

        Args:
            status: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.my_subscriptions_v1_recurr_me_subscriptions_get(
                status=status, limit=limit, offset=offset, authorization=authorization, request_options=request_options
            ),
        )

    async def verify_endpoint_v1_recurr_auth_verify_post(
        self, body: VerifyRequest | VerifyRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> VerifyResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.verify_endpoint_v1_recurr_auth_verify_post(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRecurrWithRawResponse:
        return self._with_raw_response


class RecurrWithRawResponse(BaseRawResponse[RawClient, Server]):
    def challenge_endpoint_v1_recurr_auth_challenge_post(
        self, body: ChallengeRequest | ChallengeRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ChallengeResponse, ChallengeEndpointV1RecurrAuthChallengePostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/recurr/auth/challenge"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ChallengeRequest | ChallengeRequestDict](body),
            decoder=json_decoder[ChallengeResponse],
            error_mapper=challenge_endpoint_v1_recurr_auth_challenge_post_error_mapper,
            request_options=request_options,
        )

    def my_invoices_v1_recurr_me_invoices_get(
        self,
        *,
        subscription_id: UUID | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[SubscriptionInvoiceResponse], MyInvoicesV1RecurrMeInvoicesGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/recurr/me/invoices"),
            query_params=[
                param[UUID | None]("subscription_id", subscription_id),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            headers=[param[str | None]("authorization", authorization)],
            decoder=json_decoder[list[SubscriptionInvoiceResponse]],
            error_mapper=my_invoices_v1_recurr_me_invoices_get_error_mapper,
            request_options=request_options,
        )

    def my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post(
        self,
        subscription_id: UUID,
        *,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriptionResponse, MySubscriptionCancelV1RecurrMeSubscriptionsSubscriptionIdCancelPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            subscription_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/recurr/me/subscriptions/{subscription_id}/cancel"),
            path_params=[param[UUID]("subscription_id", subscription_id)],
            headers=[param[str | None]("authorization", authorization), param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[SubscriptionResponse],
            error_mapper=my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post_error_mapper,
            request_options=request_options,
        )

    def my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get(
        self,
        subscription_id: UUID,
        *,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriptionResponse, MySubscriptionDetailV1RecurrMeSubscriptionsSubscriptionIdGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/recurr/me/subscriptions/{subscription_id}"),
            path_params=[param[UUID]("subscription_id", subscription_id)],
            headers=[param[str | None]("authorization", authorization)],
            decoder=json_decoder[SubscriptionResponse],
            error_mapper=my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get_error_mapper,
            request_options=request_options,
        )

    def my_subscriptions_v1_recurr_me_subscriptions_get(
        self,
        *,
        status: str | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[SubscriptionResponse], MySubscriptionsV1RecurrMeSubscriptionsGetErrorBody]:
        """Cross-tenant. Returns every subscription where the wallet matches a customer row, regardless of which tenant
        owns that subscription.

        Args:
            status: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/recurr/me/subscriptions"),
            query_params=[
                param[str | None]("status", status),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            headers=[param[str | None]("authorization", authorization)],
            decoder=json_decoder[list[SubscriptionResponse]],
            error_mapper=my_subscriptions_v1_recurr_me_subscriptions_get_error_mapper,
            request_options=request_options,
        )

    def verify_endpoint_v1_recurr_auth_verify_post(
        self, body: VerifyRequest | VerifyRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[VerifyResponse, VerifyEndpointV1RecurrAuthVerifyPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/recurr/auth/verify"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VerifyRequest | VerifyRequestDict](body),
            decoder=json_decoder[VerifyResponse],
            error_mapper=verify_endpoint_v1_recurr_auth_verify_post_error_mapper,
            request_options=request_options,
        )


class AsyncRecurrWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def challenge_endpoint_v1_recurr_auth_challenge_post(
        self, body: ChallengeRequest | ChallengeRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ChallengeResponse, ChallengeEndpointV1RecurrAuthChallengePostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/recurr/auth/challenge"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ChallengeRequest | ChallengeRequestDict](body),
            decoder=async_json_decoder[ChallengeResponse],
            error_mapper=challenge_endpoint_v1_recurr_auth_challenge_post_error_mapper,
            request_options=request_options,
        )

    async def my_invoices_v1_recurr_me_invoices_get(
        self,
        *,
        subscription_id: UUID | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[SubscriptionInvoiceResponse], MyInvoicesV1RecurrMeInvoicesGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/recurr/me/invoices"),
            query_params=[
                param[UUID | None]("subscription_id", subscription_id),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            headers=[param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[list[SubscriptionInvoiceResponse]],
            error_mapper=my_invoices_v1_recurr_me_invoices_get_error_mapper,
            request_options=request_options,
        )

    async def my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post(
        self,
        subscription_id: UUID,
        *,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriptionResponse, MySubscriptionCancelV1RecurrMeSubscriptionsSubscriptionIdCancelPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            subscription_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/recurr/me/subscriptions/{subscription_id}/cancel"),
            path_params=[param[UUID]("subscription_id", subscription_id)],
            headers=[param[str | None]("authorization", authorization), param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[SubscriptionResponse],
            error_mapper=my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post_error_mapper,
            request_options=request_options,
        )

    async def my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get(
        self,
        subscription_id: UUID,
        *,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriptionResponse, MySubscriptionDetailV1RecurrMeSubscriptionsSubscriptionIdGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/recurr/me/subscriptions/{subscription_id}"),
            path_params=[param[UUID]("subscription_id", subscription_id)],
            headers=[param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[SubscriptionResponse],
            error_mapper=my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get_error_mapper,
            request_options=request_options,
        )

    async def my_subscriptions_v1_recurr_me_subscriptions_get(
        self,
        *,
        status: str | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[SubscriptionResponse], MySubscriptionsV1RecurrMeSubscriptionsGetErrorBody]:
        """Cross-tenant. Returns every subscription where the wallet matches a customer row, regardless of which tenant
        owns that subscription.

        Args:
            status: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/recurr/me/subscriptions"),
            query_params=[
                param[str | None]("status", status),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            headers=[param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[list[SubscriptionResponse]],
            error_mapper=my_subscriptions_v1_recurr_me_subscriptions_get_error_mapper,
            request_options=request_options,
        )

    async def verify_endpoint_v1_recurr_auth_verify_post(
        self, body: VerifyRequest | VerifyRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[VerifyResponse, VerifyEndpointV1RecurrAuthVerifyPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/recurr/auth/verify"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VerifyRequest | VerifyRequestDict](body),
            decoder=async_json_decoder[VerifyResponse],
            error_mapper=verify_endpoint_v1_recurr_auth_verify_post_error_mapper,
            request_options=request_options,
        )
