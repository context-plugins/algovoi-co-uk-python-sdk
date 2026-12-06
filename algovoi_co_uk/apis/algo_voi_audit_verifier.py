from __future__ import annotations

from typing import Any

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
    raw_error_response,
    unwrap,
)
from ..server.server import Server


class AlgoVoiAuditVerifier:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = AlgoVoiAuditVerifierWithRawResponse(client, server)

    def root_get(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.root_get(request_options=request_options))

    @property
    def with_raw_response(self) -> AlgoVoiAuditVerifierWithRawResponse:
        return self._with_raw_response


class AsyncAlgoVoiAuditVerifier:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncAlgoVoiAuditVerifierWithRawResponse(client, server)

    async def root_get(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.root_get(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAlgoVoiAuditVerifierWithRawResponse:
        return self._with_raw_response


class AlgoVoiAuditVerifierWithRawResponse(BaseRawResponse[RawClient, Server]):
    def root_get(self, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/"),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncAlgoVoiAuditVerifierWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def root_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/"),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
