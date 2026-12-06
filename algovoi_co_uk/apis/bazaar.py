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


class Bazaar:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = BazaarWithRawResponse(client, server)

    def discovery_resources_discovery_resources_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Return the Bazaar-shaped list of x402-payable resources on this facilitator. See module docstring for schema
        + scope.

        The Agent Trust Bench has its own Bazaar surface at https://agent-trust-bench.algovoi.co.uk/discovery/resources
        since the bench was extracted to its own service on VM4 (2026-05-09). This gateway's catalog is now scoped to
        tenant resources only; bench resources are advertised by the bench's own discovery endpoint as the canonical
        source. A ``related_facilitators`` hint points Bazaar crawlers at the bench so cross-facilitator discovery still
        works.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.discovery_resources_discovery_resources_get(request_options=request_options)
        )

    @property
    def with_raw_response(self) -> BazaarWithRawResponse:
        return self._with_raw_response


class AsyncBazaar:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncBazaarWithRawResponse(client, server)

    async def discovery_resources_discovery_resources_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Return the Bazaar-shaped list of x402-payable resources on this facilitator. See module docstring for schema
        + scope.

        The Agent Trust Bench has its own Bazaar surface at https://agent-trust-bench.algovoi.co.uk/discovery/resources
        since the bench was extracted to its own service on VM4 (2026-05-09). This gateway's catalog is now scoped to
        tenant resources only; bench resources are advertised by the bench's own discovery endpoint as the canonical
        source. A ``related_facilitators`` hint points Bazaar crawlers at the bench so cross-facilitator discovery still
        works.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.discovery_resources_discovery_resources_get(request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncBazaarWithRawResponse:
        return self._with_raw_response


class BazaarWithRawResponse(BaseRawResponse[RawClient, Server]):
    def discovery_resources_discovery_resources_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Return the Bazaar-shaped list of x402-payable resources on this facilitator. See module docstring for schema
        + scope.

        The Agent Trust Bench has its own Bazaar surface at https://agent-trust-bench.algovoi.co.uk/discovery/resources
        since the bench was extracted to its own service on VM4 (2026-05-09). This gateway's catalog is now scoped to
        tenant resources only; bench resources are advertised by the bench's own discovery endpoint as the canonical
        source. A ``related_facilitators`` hint points Bazaar crawlers at the bench so cross-facilitator discovery still
        works.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/discovery/resources"),
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncBazaarWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def discovery_resources_discovery_resources_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Return the Bazaar-shaped list of x402-payable resources on this facilitator. See module docstring for schema
        + scope.

        The Agent Trust Bench has its own Bazaar surface at https://agent-trust-bench.algovoi.co.uk/discovery/resources
        since the bench was extracted to its own service on VM4 (2026-05-09). This gateway's catalog is now scoped to
        tenant resources only; bench resources are advertised by the bench's own discovery endpoint as the canonical
        source. A ``related_facilitators`` hint points Bazaar crawlers at the bench so cross-facilitator discovery still
        works.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/discovery/resources"),
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
