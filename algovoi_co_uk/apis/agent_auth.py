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
from ..errors.exchange_atb_cert_auth_token_post_error import (
    ExchangeAtbCertAuthTokenPostErrorBody,
    exchange_atb_cert_auth_token_post_error_mapper,
)
from ..errors.session_status_auth_token_status_get_error import (
    SessionStatusAuthTokenStatusGetErrorBody,
    session_status_auth_token_status_get_error_mapper,
)
from ..models.session_status_response import SessionStatusResponse
from ..models.token_request import TokenRequest, TokenRequestDict
from ..models.token_response import TokenResponse
from ..server.server import Server


class AgentAuth:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = AgentAuthWithRawResponse(client, server)

    def exchange_atb_cert_auth_token_post(
        self,
        body: TokenRequest | TokenRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TokenResponse:
        """Exchange an ATB ZKP certificate for an agent session token.

        Requires normal API key auth (X-Tenant-Id + Authorization: Bearer ) for this request only. The returned token is
        used for all subsequent calls within the session.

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
            self._with_raw_response.exchange_atb_cert_auth_token_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def session_status_auth_token_status_get(
        self, *, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> SessionStatusResponse:
        """Return spend vs cap for a live agent session token.

        Pass the session token as ``Authorization: Bearer ``. This endpoint does NOT require X-Tenant-Id — the tenant_id
        is read from the token claims. Returns 401 if the token is invalid or expired.

        Args:
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.session_status_auth_token_status_get(
                authorization=authorization, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AgentAuthWithRawResponse:
        return self._with_raw_response


class AsyncAgentAuth:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncAgentAuthWithRawResponse(client, server)

    async def exchange_atb_cert_auth_token_post(
        self,
        body: TokenRequest | TokenRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TokenResponse:
        """Exchange an ATB ZKP certificate for an agent session token.

        Requires normal API key auth (X-Tenant-Id + Authorization: Bearer ) for this request only. The returned token is
        used for all subsequent calls within the session.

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
            await self._with_raw_response.exchange_atb_cert_auth_token_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def session_status_auth_token_status_get(
        self, *, authorization: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SessionStatusResponse:
        """Return spend vs cap for a live agent session token.

        Pass the session token as ``Authorization: Bearer ``. This endpoint does NOT require X-Tenant-Id — the tenant_id
        is read from the token claims. Returns 401 if the token is invalid or expired.

        Args:
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.session_status_auth_token_status_get(
                authorization=authorization, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAgentAuthWithRawResponse:
        return self._with_raw_response


class AgentAuthWithRawResponse(BaseRawResponse[RawClient, Server]):
    def exchange_atb_cert_auth_token_post(
        self,
        body: TokenRequest | TokenRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TokenResponse, ExchangeAtbCertAuthTokenPostErrorBody]:
        """Exchange an ATB ZKP certificate for an agent session token.

        Requires normal API key auth (X-Tenant-Id + Authorization: Bearer ) for this request only. The returned token is
        used for all subsequent calls within the session.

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
            url_template=self._server.default("/auth/token"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[TokenRequest | TokenRequestDict](body),
            decoder=json_decoder[TokenResponse],
            error_mapper=exchange_atb_cert_auth_token_post_error_mapper,
            request_options=request_options,
        )

    def session_status_auth_token_status_get(
        self, *, authorization: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SessionStatusResponse, SessionStatusAuthTokenStatusGetErrorBody]:
        """Return spend vs cap for a live agent session token.

        Pass the session token as ``Authorization: Bearer ``. This endpoint does NOT require X-Tenant-Id — the tenant_id
        is read from the token claims. Returns 401 if the token is invalid or expired.

        Args:
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/auth/token/status"),
            headers=[param[str | None]("authorization", authorization)],
            decoder=json_decoder[SessionStatusResponse],
            error_mapper=session_status_auth_token_status_get_error_mapper,
            request_options=request_options,
        )


class AsyncAgentAuthWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def exchange_atb_cert_auth_token_post(
        self,
        body: TokenRequest | TokenRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TokenResponse, ExchangeAtbCertAuthTokenPostErrorBody]:
        """Exchange an ATB ZKP certificate for an agent session token.

        Requires normal API key auth (X-Tenant-Id + Authorization: Bearer ) for this request only. The returned token is
        used for all subsequent calls within the session.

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
            url_template=self._server.default("/auth/token"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[TokenRequest | TokenRequestDict](body),
            decoder=async_json_decoder[TokenResponse],
            error_mapper=exchange_atb_cert_auth_token_post_error_mapper,
            request_options=request_options,
        )

    async def session_status_auth_token_status_get(
        self, *, authorization: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SessionStatusResponse, SessionStatusAuthTokenStatusGetErrorBody]:
        """Return spend vs cap for a live agent session token.

        Pass the session token as ``Authorization: Bearer ``. This endpoint does NOT require X-Tenant-Id — the tenant_id
        is read from the token claims. Returns 401 if the token is invalid or expired.

        Args:
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/auth/token/status"),
            headers=[param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[SessionStatusResponse],
            error_mapper=session_status_auth_token_status_get_error_mapper,
            request_options=request_options,
        )
