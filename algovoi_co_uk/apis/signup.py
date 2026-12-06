from __future__ import annotations

from typing import Any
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
from ..errors.cloud_signup_proxy_cloud_signup_create_post_error import (
    CloudSignupProxyCloudSignupCreatePostErrorBody,
    cloud_signup_proxy_cloud_signup_create_post_error_mapper,
)
from ..errors.signup_proxy_signup_create_post_error import (
    SignupProxySignupCreatePostErrorBody,
    signup_proxy_signup_create_post_error_mapper,
)
from ..server.server import Server


class Signup:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = SignupWithRawResponse(client, server)

    def cloud_signup_proxy_cloud_signup_create_post(
        self, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Proxy email/cloud signup request to control plane.

        Rate limited at 5/hour per real client IP — same enforcement as wallet signup.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.cloud_signup_proxy_cloud_signup_create_post(body, request_options=request_options)
        )

    def signup_proxy_signup_create_post(
        self, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Proxy wallet signup request to control plane.

        Rate limited at 5/hour per real client IP (via X-Real-IP / X-Forwarded-For). This limit is the real enforcement
        point — the control_plane's limiter sees only the gateway container IP so it's a shared bucket.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(self._with_raw_response.signup_proxy_signup_create_post(body, request_options=request_options))

    @property
    def with_raw_response(self) -> SignupWithRawResponse:
        return self._with_raw_response


class AsyncSignup:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncSignupWithRawResponse(client, server)

    async def cloud_signup_proxy_cloud_signup_create_post(
        self, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Proxy email/cloud signup request to control plane.

        Rate limited at 5/hour per real client IP — same enforcement as wallet signup.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.cloud_signup_proxy_cloud_signup_create_post(
                body, request_options=request_options
            ),
        )

    async def signup_proxy_signup_create_post(
        self, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Proxy wallet signup request to control plane.

        Rate limited at 5/hour per real client IP (via X-Real-IP / X-Forwarded-For). This limit is the real enforcement
        point — the control_plane's limiter sees only the gateway container IP so it's a shared bucket.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.signup_proxy_signup_create_post(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSignupWithRawResponse:
        return self._with_raw_response


class SignupWithRawResponse(BaseRawResponse[RawClient, Server]):
    def cloud_signup_proxy_cloud_signup_create_post(
        self, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, CloudSignupProxyCloudSignupCreatePostErrorBody]:
        """Proxy email/cloud signup request to control plane.

        Rate limited at 5/hour per real client IP — same enforcement as wallet signup.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cloud-signup/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            decoder=json_decoder[Any],
            error_mapper=cloud_signup_proxy_cloud_signup_create_post_error_mapper,
            request_options=request_options,
        )

    def signup_proxy_signup_create_post(
        self, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, SignupProxySignupCreatePostErrorBody]:
        """Proxy wallet signup request to control plane.

        Rate limited at 5/hour per real client IP (via X-Real-IP / X-Forwarded-For). This limit is the real enforcement
        point — the control_plane's limiter sees only the gateway container IP so it's a shared bucket.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/signup/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            decoder=json_decoder[Any],
            error_mapper=signup_proxy_signup_create_post_error_mapper,
            request_options=request_options,
        )


class AsyncSignupWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def cloud_signup_proxy_cloud_signup_create_post(
        self, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, CloudSignupProxyCloudSignupCreatePostErrorBody]:
        """Proxy email/cloud signup request to control plane.

        Rate limited at 5/hour per real client IP — same enforcement as wallet signup.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cloud-signup/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            decoder=async_json_decoder[Any],
            error_mapper=cloud_signup_proxy_cloud_signup_create_post_error_mapper,
            request_options=request_options,
        )

    async def signup_proxy_signup_create_post(
        self, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, SignupProxySignupCreatePostErrorBody]:
        """Proxy wallet signup request to control plane.

        Rate limited at 5/hour per real client IP (via X-Real-IP / X-Forwarded-For). This limit is the real enforcement
        point — the control_plane's limiter sees only the gateway container IP so it's a shared bucket.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/signup/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            decoder=async_json_decoder[Any],
            error_mapper=signup_proxy_signup_create_post_error_mapper,
            request_options=request_options,
        )
