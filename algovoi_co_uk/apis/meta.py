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
from ..models.health_response import HealthResponse
from ..server.server import Server


class Meta:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = MetaWithRawResponse(client, server)

    def get_stats(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Returns global counts: total challenges issued, payments claimed, payments verified, and per-profile
        breakdowns. The HTML dashboard for the same data lives at /stats.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Stats

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_stats(request_options=request_options))

    def health(self, *, request_options: RequestOptionsOrDict | None = None) -> HealthResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Service healthy

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.health(request_options=request_options))

    def openapi_schema(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OpenAPI 3.1.0 schema

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.openapi_schema(request_options=request_options))

    @property
    def with_raw_response(self) -> MetaWithRawResponse:
        return self._with_raw_response


class AsyncMeta:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncMetaWithRawResponse(client, server)

    async def get_stats(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Returns global counts: total challenges issued, payments claimed, payments verified, and per-profile
        breakdowns. The HTML dashboard for the same data lives at /stats.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Stats

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_stats(request_options=request_options))

    async def health(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> HealthResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Service healthy

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.health(request_options=request_options))

    async def openapi_schema(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OpenAPI 3.1.0 schema

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.openapi_schema(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMetaWithRawResponse:
        return self._with_raw_response


class MetaWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_stats(self, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]:
        """Returns global counts: total challenges issued, payments claimed, payments verified, and per-profile
        breakdowns. The HTML dashboard for the same data lives at /stats.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_algo_voi_agent_trust_bench_discovery_api("/stats.json"),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def health(self, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[HealthResponse, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_algo_voi_agent_trust_bench_discovery_api("/health"),
            decoder=json_decoder[HealthResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def openapi_schema(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_algo_voi_agent_trust_bench_discovery_api("/openapi.json"),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncMetaWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_stats(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Returns global counts: total challenges issued, payments claimed, payments verified, and per-profile
        breakdowns. The HTML dashboard for the same data lives at /stats.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_algo_voi_agent_trust_bench_discovery_api("/stats.json"),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def health(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[HealthResponse, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_algo_voi_agent_trust_bench_discovery_api("/health"),
            decoder=async_json_decoder[HealthResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def openapi_schema(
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
            url_template=self._server.default_algo_voi_agent_trust_bench_discovery_api("/openapi.json"),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
