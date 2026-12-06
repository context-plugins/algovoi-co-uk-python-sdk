from __future__ import annotations

from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_text_decoder,
    param,
    text_decoder,
    unwrap,
)
from ..errors.public_cancel_commit_subscription_cancel_secret_cancel_post_error import (
    PublicCancelCommitSubscriptionCancelSecretCancelPostErrorBody,
    public_cancel_commit_subscription_cancel_secret_cancel_post_error_mapper,
)
from ..errors.public_cancel_page_subscription_cancel_secret_cancel_get_error import (
    PublicCancelPageSubscriptionCancelSecretCancelGetErrorBody,
    public_cancel_page_subscription_cancel_secret_cancel_get_error_mapper,
)
from ..server.server import Server


class Public:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = PublicWithRawResponse(client, server)

    def public_cancel_commit_subscription_cancel_secret_cancel_post(
        self, cancel_secret: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Send a ``POST`` request.

        Args:
            cancel_secret: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.public_cancel_commit_subscription_cancel_secret_cancel_post(
                cancel_secret, request_options=request_options
            ),
        )

    def public_cancel_page_subscription_cancel_secret_cancel_get(
        self, cancel_secret: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Public page — single-use cancel link given to customer at signup. GET shows a confirmation page; POST commits
        the cancellation.

        Args:
            cancel_secret: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.public_cancel_page_subscription_cancel_secret_cancel_get(
                cancel_secret, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PublicWithRawResponse:
        return self._with_raw_response


class AsyncPublic:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncPublicWithRawResponse(client, server)

    async def public_cancel_commit_subscription_cancel_secret_cancel_post(
        self, cancel_secret: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Send a ``POST`` request.

        Args:
            cancel_secret: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.public_cancel_commit_subscription_cancel_secret_cancel_post(
                cancel_secret, request_options=request_options
            ),
        )

    async def public_cancel_page_subscription_cancel_secret_cancel_get(
        self, cancel_secret: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Public page — single-use cancel link given to customer at signup. GET shows a confirmation page; POST commits
        the cancellation.

        Args:
            cancel_secret: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.public_cancel_page_subscription_cancel_secret_cancel_get(
                cancel_secret, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPublicWithRawResponse:
        return self._with_raw_response


class PublicWithRawResponse(BaseRawResponse[RawClient, Server]):
    def public_cancel_commit_subscription_cancel_secret_cancel_post(
        self, cancel_secret: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, PublicCancelCommitSubscriptionCancelSecretCancelPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            cancel_secret: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/subscription/{cancel_secret}/cancel"),
            path_params=[param[str]("cancel_secret", cancel_secret)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=text_decoder[str],
            error_mapper=public_cancel_commit_subscription_cancel_secret_cancel_post_error_mapper,
            request_options=request_options,
        )

    def public_cancel_page_subscription_cancel_secret_cancel_get(
        self, cancel_secret: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, PublicCancelPageSubscriptionCancelSecretCancelGetErrorBody]:
        """Public page — single-use cancel link given to customer at signup. GET shows a confirmation page; POST commits
        the cancellation.

        Args:
            cancel_secret: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/subscription/{cancel_secret}/cancel"),
            path_params=[param[str]("cancel_secret", cancel_secret)],
            decoder=text_decoder[str],
            error_mapper=public_cancel_page_subscription_cancel_secret_cancel_get_error_mapper,
            request_options=request_options,
        )


class AsyncPublicWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def public_cancel_commit_subscription_cancel_secret_cancel_post(
        self, cancel_secret: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, PublicCancelCommitSubscriptionCancelSecretCancelPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            cancel_secret: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/subscription/{cancel_secret}/cancel"),
            path_params=[param[str]("cancel_secret", cancel_secret)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_text_decoder[str],
            error_mapper=public_cancel_commit_subscription_cancel_secret_cancel_post_error_mapper,
            request_options=request_options,
        )

    async def public_cancel_page_subscription_cancel_secret_cancel_get(
        self, cancel_secret: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, PublicCancelPageSubscriptionCancelSecretCancelGetErrorBody]:
        """Public page — single-use cancel link given to customer at signup. GET shows a confirmation page; POST commits
        the cancellation.

        Args:
            cancel_secret: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/subscription/{cancel_secret}/cancel"),
            path_params=[param[str]("cancel_secret", cancel_secret)],
            decoder=async_text_decoder[str],
            error_mapper=public_cancel_page_subscription_cancel_secret_cancel_get_error_mapper,
            request_options=request_options,
        )
