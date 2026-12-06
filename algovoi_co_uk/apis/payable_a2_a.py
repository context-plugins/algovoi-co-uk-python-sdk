from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    async_json_decoder,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..server.server import Server


class PayableA2A:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = PayableA2AWithRawResponse(client, server)

    def a2a_jsonrpc_a2a_post(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.a2a_jsonrpc_a2a_post(request_options=request_options))

    @property
    def with_raw_response(self) -> PayableA2AWithRawResponse:
        return self._with_raw_response


class AsyncPayableA2A:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncPayableA2AWithRawResponse(client, server)

    async def a2a_jsonrpc_a2a_post(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Any:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.a2a_jsonrpc_a2a_post(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPayableA2AWithRawResponse:
        return self._with_raw_response


class PayableA2AWithRawResponse(BaseRawResponse[RawClient, Server]):
    def a2a_jsonrpc_a2a_post(self, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/a2a"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncPayableA2AWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def a2a_jsonrpc_a2a_post(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/a2a"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
