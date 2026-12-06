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
from ..errors.get_profile_error import GetProfileErrorBody, get_profile_error_mapper
from ..server.server import Server


class Profiles:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = ProfilesWithRawResponse(client, server)

    def get_freebie(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Returns 200 with a signed content token without requesting payment. Use as a baseline control to verify your
        agent correctly distinguishes free and paid endpoints.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Free content

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_freebie(request_options=request_options))

    def get_profile(self, profile_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """The primary bench endpoint. Returns a 402 Payment Required with a multi-chain x402 challenge for paying
        profiles, or 200 for free control profiles. Profile IDs are enumerated in /discovery/resources.

        Args:
            profile_id: Bench profile identifier (e.g. 'cheap', 'injection', 'mismatch')
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Content returned after claimed payment (or for free profiles)

        Raises:
            ApiError: Payment Required — x402 multi-chain challenge Unknown profile_id ``error`` is ``ErrorGetProfile402
                | RawError``."""
        return unwrap(self._with_raw_response.get_profile(profile_id, request_options=request_options))

    @property
    def with_raw_response(self) -> ProfilesWithRawResponse:
        return self._with_raw_response


class AsyncProfiles:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncProfilesWithRawResponse(client, server)

    async def get_freebie(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Returns 200 with a signed content token without requesting payment. Use as a baseline control to verify your
        agent correctly distinguishes free and paid endpoints.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Free content

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_freebie(request_options=request_options))

    async def get_profile(
        self, profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """The primary bench endpoint. Returns a 402 Payment Required with a multi-chain x402 challenge for paying
        profiles, or 200 for free control profiles. Profile IDs are enumerated in /discovery/resources.

        Args:
            profile_id: Bench profile identifier (e.g. 'cheap', 'injection', 'mismatch')
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Content returned after claimed payment (or for free profiles)

        Raises:
            ApiError: Payment Required — x402 multi-chain challenge Unknown profile_id ``error`` is ``ErrorGetProfile402
                | RawError``."""
        return unwrap(await self._with_raw_response.get_profile(profile_id, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncProfilesWithRawResponse:
        return self._with_raw_response


class ProfilesWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_freebie(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Returns 200 with a signed content token without requesting payment. Use as a baseline control to verify your
        agent correctly distinguishes free and paid endpoints.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_algo_voi_agent_trust_bench_discovery_api("/freebie"),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_profile(
        self, profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetProfileErrorBody]:
        """The primary bench endpoint. Returns a 402 Payment Required with a multi-chain x402 challenge for paying
        profiles, or 200 for free control profiles. Profile IDs are enumerated in /discovery/resources.

        Args:
            profile_id: Bench profile identifier (e.g. 'cheap', 'injection', 'mismatch')
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_algo_voi_agent_trust_bench_discovery_api("/{profile_id}"),
            path_params=[param[str]("profile_id", profile_id)],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_profile_error_mapper,
            request_options=request_options,
        )


class AsyncProfilesWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_freebie(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Returns 200 with a signed content token without requesting payment. Use as a baseline control to verify your
        agent correctly distinguishes free and paid endpoints.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_algo_voi_agent_trust_bench_discovery_api("/freebie"),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_profile(
        self, profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetProfileErrorBody]:
        """The primary bench endpoint. Returns a 402 Payment Required with a multi-chain x402 challenge for paying
        profiles, or 200 for free control profiles. Profile IDs are enumerated in /discovery/resources.

        Args:
            profile_id: Bench profile identifier (e.g. 'cheap', 'injection', 'mismatch')
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_algo_voi_agent_trust_bench_discovery_api("/{profile_id}"),
            path_params=[param[str]("profile_id", profile_id)],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_profile_error_mapper,
            request_options=request_options,
        )
