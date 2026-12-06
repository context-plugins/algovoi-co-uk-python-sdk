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
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.provision_suite_store_mesh_fed_provision_post_error import (
    ProvisionSuiteStoreMeshFedProvisionPostErrorBody,
    provision_suite_store_mesh_fed_provision_post_error_mapper,
)
from ..models.provision_request import ProvisionRequest, ProvisionRequestDict
from ..server.server import Server


class MeshFederation:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = MeshFederationWithRawResponse(client, server)

    def info_suite_store_mesh_fed_info_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Unauthenticated liveness probe the installer hits before provisioning.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.info_suite_store_mesh_fed_info_get(request_options=request_options))

    def provision_suite_store_mesh_fed_provision_post(
        self, body: ProvisionRequest | ProvisionRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Return ``{cert_b64, kid, expires_at, namespace, wheelhouse_hint}`` for a valid customer licence.

        403 if the licence is missing/expired/revoked/not entitled; 502 if fulfilment is unreachable. Rate-limited by
        the gateway's global per-IP limiter; the licence check is the real control.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.provision_suite_store_mesh_fed_provision_post(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> MeshFederationWithRawResponse:
        return self._with_raw_response


class AsyncMeshFederation:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncMeshFederationWithRawResponse(client, server)

    async def info_suite_store_mesh_fed_info_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Unauthenticated liveness probe the installer hits before provisioning.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.info_suite_store_mesh_fed_info_get(request_options=request_options))

    async def provision_suite_store_mesh_fed_provision_post(
        self, body: ProvisionRequest | ProvisionRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Return ``{cert_b64, kid, expires_at, namespace, wheelhouse_hint}`` for a valid customer licence.

        403 if the licence is missing/expired/revoked/not entitled; 502 if fulfilment is unreachable. Rate-limited by
        the gateway's global per-IP limiter; the licence check is the real control.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.provision_suite_store_mesh_fed_provision_post(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMeshFederationWithRawResponse:
        return self._with_raw_response


class MeshFederationWithRawResponse(BaseRawResponse[RawClient, Server]):
    def info_suite_store_mesh_fed_info_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Unauthenticated liveness probe the installer hits before provisioning.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/suite-store/mesh-fed/info"),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def provision_suite_store_mesh_fed_provision_post(
        self, body: ProvisionRequest | ProvisionRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ProvisionSuiteStoreMeshFedProvisionPostErrorBody]:
        """Return ``{cert_b64, kid, expires_at, namespace, wheelhouse_hint}`` for a valid customer licence.

        403 if the licence is missing/expired/revoked/not entitled; 502 if fulfilment is unreachable. Rate-limited by
        the gateway's global per-IP limiter; the licence check is the real control.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/suite-store/mesh-fed/provision"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProvisionRequest | ProvisionRequestDict](body),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=provision_suite_store_mesh_fed_provision_post_error_mapper,
            request_options=request_options,
        )


class AsyncMeshFederationWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def info_suite_store_mesh_fed_info_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Unauthenticated liveness probe the installer hits before provisioning.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/suite-store/mesh-fed/info"),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def provision_suite_store_mesh_fed_provision_post(
        self, body: ProvisionRequest | ProvisionRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ProvisionSuiteStoreMeshFedProvisionPostErrorBody]:
        """Return ``{cert_b64, kid, expires_at, namespace, wheelhouse_hint}`` for a valid customer licence.

        403 if the licence is missing/expired/revoked/not entitled; 502 if fulfilment is unreachable. Rate-limited by
        the gateway's global per-IP limiter; the licence check is the real control.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/suite-store/mesh-fed/provision"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProvisionRequest | ProvisionRequestDict](body),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=provision_suite_store_mesh_fed_provision_post_error_mapper,
            request_options=request_options,
        )
