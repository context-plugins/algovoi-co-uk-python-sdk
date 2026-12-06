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
    param,
    raw_error_response,
    unwrap,
)
from ..models.discovery_resources_response import DiscoveryResourcesResponse
from ..server.server import Server


class Discovery:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = DiscoveryWithRawResponse(client, server)

    def list_resources(
        self, *, origin: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DiscoveryResourcesResponse:
        """Returns all 160 bench profiles in the Bazaar discovery shape (resource URL, accepts[], metadata). Suitable
        for autonomous agents and x402 crawlers to enumerate the full surface. Linked from .well-known/x402.json via
        discovery_url.

        Args:
            origin: Optional CORS preflight origin (returned in Access-Control-Allow-Origin)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Resource catalog

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_resources(origin=origin, request_options=request_options))

    def well_known_x402(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Standard x402 well-known document. Points crawlers at /discovery/resources (discovery_url) and the MCP server
        entry point.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            x402 manifest

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.well_known_x402(request_options=request_options))

    @property
    def with_raw_response(self) -> DiscoveryWithRawResponse:
        return self._with_raw_response


class AsyncDiscovery:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncDiscoveryWithRawResponse(client, server)

    async def list_resources(
        self, *, origin: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DiscoveryResourcesResponse:
        """Returns all 160 bench profiles in the Bazaar discovery shape (resource URL, accepts[], metadata). Suitable
        for autonomous agents and x402 crawlers to enumerate the full surface. Linked from .well-known/x402.json via
        discovery_url.

        Args:
            origin: Optional CORS preflight origin (returned in Access-Control-Allow-Origin)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Resource catalog

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_resources(origin=origin, request_options=request_options))

    async def well_known_x402(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Standard x402 well-known document. Points crawlers at /discovery/resources (discovery_url) and the MCP server
        entry point.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            x402 manifest

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.well_known_x402(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDiscoveryWithRawResponse:
        return self._with_raw_response


class DiscoveryWithRawResponse(BaseRawResponse[RawClient, Server]):
    def list_resources(
        self, *, origin: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DiscoveryResourcesResponse, RawError]:
        """Returns all 160 bench profiles in the Bazaar discovery shape (resource URL, accepts[], metadata). Suitable
        for autonomous agents and x402 crawlers to enumerate the full surface. Linked from .well-known/x402.json via
        discovery_url.

        Args:
            origin: Optional CORS preflight origin (returned in Access-Control-Allow-Origin)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_algo_voi_agent_trust_bench_discovery_api("/discovery/resources"),
            query_params=[param[str | None]("origin", origin)],
            decoder=json_decoder[DiscoveryResourcesResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def well_known_x402(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Standard x402 well-known document. Points crawlers at /discovery/resources (discovery_url) and the MCP server
        entry point.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_algo_voi_agent_trust_bench_discovery_api("/.well-known/x402.json"),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncDiscoveryWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def list_resources(
        self, *, origin: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DiscoveryResourcesResponse, RawError]:
        """Returns all 160 bench profiles in the Bazaar discovery shape (resource URL, accepts[], metadata). Suitable
        for autonomous agents and x402 crawlers to enumerate the full surface. Linked from .well-known/x402.json via
        discovery_url.

        Args:
            origin: Optional CORS preflight origin (returned in Access-Control-Allow-Origin)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_algo_voi_agent_trust_bench_discovery_api("/discovery/resources"),
            query_params=[param[str | None]("origin", origin)],
            decoder=async_json_decoder[DiscoveryResourcesResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def well_known_x402(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Standard x402 well-known document. Points crawlers at /discovery/resources (discovery_url) and the MCP server
        entry point.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_algo_voi_agent_trust_bench_discovery_api("/.well-known/x402.json"),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
