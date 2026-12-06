from __future__ import annotations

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
from ..errors.confirm_token_v1_recurring_auth_token_confirm_post_error import (
    ConfirmTokenV1RecurringAuthTokenConfirmPostErrorBody,
    confirm_token_v1_recurring_auth_token_confirm_post_error_mapper,
)
from ..errors.resolve_token_v1_recurring_auth_token_get_error import (
    ResolveTokenV1RecurringAuthTokenGetErrorBody,
    resolve_token_v1_recurring_auth_token_get_error_mapper,
)
from ..models.hosted_auth_confirm_request import HostedAuthConfirmRequest, HostedAuthConfirmRequestDict
from ..models.hosted_auth_confirm_response import HostedAuthConfirmResponse
from ..models.hosted_auth_resolve_response import HostedAuthResolveResponse
from ..server.server import Server


class RecurringHostedAuth:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = RecurringHostedAuthWithRawResponse(client, server)

    def confirm_token_v1_recurring_auth_token_confirm_post(
        self,
        token: str,
        body: HostedAuthConfirmRequest | HostedAuthConfirmRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> HostedAuthConfirmResponse:
        """Called by recurr.algovoi.co.uk after the customer's wallet has signed and the on-chain transaction has
        landed. Fires a sanctions screen on the wallet address (pre-activation gate) and writes authority_signed +
        authority_confirmed audit-chain events. Idempotent: re-confirms with the same on_chain_address return 200 with
        the existing row; mismatched address returns 409.

        Args:
            token: Value sent with the request.
            body: The request body.
            idempotency_key: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.confirm_token_v1_recurring_auth_token_confirm_post(
                token, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def resolve_token_v1_recurring_auth_token_get(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> HostedAuthResolveResponse:
        """Public endpoint consumed by recurr.algovoi.co.uk to render the Authority Summary Card. Returns 410 Gone in
        constant time for any not-found / expired / consumed token to prevent enumeration.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.resolve_token_v1_recurring_auth_token_get(token, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> RecurringHostedAuthWithRawResponse:
        return self._with_raw_response


class AsyncRecurringHostedAuth:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncRecurringHostedAuthWithRawResponse(client, server)

    async def confirm_token_v1_recurring_auth_token_confirm_post(
        self,
        token: str,
        body: HostedAuthConfirmRequest | HostedAuthConfirmRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> HostedAuthConfirmResponse:
        """Called by recurr.algovoi.co.uk after the customer's wallet has signed and the on-chain transaction has
        landed. Fires a sanctions screen on the wallet address (pre-activation gate) and writes authority_signed +
        authority_confirmed audit-chain events. Idempotent: re-confirms with the same on_chain_address return 200 with
        the existing row; mismatched address returns 409.

        Args:
            token: Value sent with the request.
            body: The request body.
            idempotency_key: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.confirm_token_v1_recurring_auth_token_confirm_post(
                token, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def resolve_token_v1_recurring_auth_token_get(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> HostedAuthResolveResponse:
        """Public endpoint consumed by recurr.algovoi.co.uk to render the Authority Summary Card. Returns 410 Gone in
        constant time for any not-found / expired / consumed token to prevent enumeration.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.resolve_token_v1_recurring_auth_token_get(
                token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRecurringHostedAuthWithRawResponse:
        return self._with_raw_response


class RecurringHostedAuthWithRawResponse(BaseRawResponse[RawClient, Server]):
    def confirm_token_v1_recurring_auth_token_confirm_post(
        self,
        token: str,
        body: HostedAuthConfirmRequest | HostedAuthConfirmRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[HostedAuthConfirmResponse, ConfirmTokenV1RecurringAuthTokenConfirmPostErrorBody]:
        """Called by recurr.algovoi.co.uk after the customer's wallet has signed and the on-chain transaction has
        landed. Fires a sanctions screen on the wallet address (pre-activation gate) and writes authority_signed +
        authority_confirmed audit-chain events. Idempotent: re-confirms with the same on_chain_address return 200 with
        the existing row; mismatched address returns 409.

        Args:
            token: Value sent with the request.
            body: The request body.
            idempotency_key: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/recurring/auth/{token}/confirm"),
            path_params=[param[str]("token", token)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[HostedAuthConfirmRequest | HostedAuthConfirmRequestDict](body),
            decoder=json_decoder[HostedAuthConfirmResponse],
            error_mapper=confirm_token_v1_recurring_auth_token_confirm_post_error_mapper,
            request_options=request_options,
        )

    def resolve_token_v1_recurring_auth_token_get(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[HostedAuthResolveResponse, ResolveTokenV1RecurringAuthTokenGetErrorBody]:
        """Public endpoint consumed by recurr.algovoi.co.uk to render the Authority Summary Card. Returns 410 Gone in
        constant time for any not-found / expired / consumed token to prevent enumeration.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/recurring/auth/{token}"),
            path_params=[param[str]("token", token)],
            decoder=json_decoder[HostedAuthResolveResponse],
            error_mapper=resolve_token_v1_recurring_auth_token_get_error_mapper,
            request_options=request_options,
        )


class AsyncRecurringHostedAuthWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def confirm_token_v1_recurring_auth_token_confirm_post(
        self,
        token: str,
        body: HostedAuthConfirmRequest | HostedAuthConfirmRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[HostedAuthConfirmResponse, ConfirmTokenV1RecurringAuthTokenConfirmPostErrorBody]:
        """Called by recurr.algovoi.co.uk after the customer's wallet has signed and the on-chain transaction has
        landed. Fires a sanctions screen on the wallet address (pre-activation gate) and writes authority_signed +
        authority_confirmed audit-chain events. Idempotent: re-confirms with the same on_chain_address return 200 with
        the existing row; mismatched address returns 409.

        Args:
            token: Value sent with the request.
            body: The request body.
            idempotency_key: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/recurring/auth/{token}/confirm"),
            path_params=[param[str]("token", token)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[HostedAuthConfirmRequest | HostedAuthConfirmRequestDict](body),
            decoder=async_json_decoder[HostedAuthConfirmResponse],
            error_mapper=confirm_token_v1_recurring_auth_token_confirm_post_error_mapper,
            request_options=request_options,
        )

    async def resolve_token_v1_recurring_auth_token_get(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[HostedAuthResolveResponse, ResolveTokenV1RecurringAuthTokenGetErrorBody]:
        """Public endpoint consumed by recurr.algovoi.co.uk to render the Authority Summary Card. Returns 410 Gone in
        constant time for any not-found / expired / consumed token to prevent enumeration.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/recurring/auth/{token}"),
            path_params=[param[str]("token", token)],
            decoder=async_json_decoder[HostedAuthResolveResponse],
            error_mapper=resolve_token_v1_recurring_auth_token_get_error_mapper,
            request_options=request_options,
        )
