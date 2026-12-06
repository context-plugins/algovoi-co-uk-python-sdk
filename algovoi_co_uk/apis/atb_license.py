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
from ..errors.activate_atb_license_activate_post_error import (
    ActivateAtbLicenseActivatePostErrorBody,
    activate_atb_license_activate_post_error_mapper,
)
from ..models.activate_request import ActivateRequest, ActivateRequestDict
from ..models.activate_response import ActivateResponse
from ..server.server import Server


class AtbLicense:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = AtbLicenseWithRawResponse(client, server)

    def activate_atb_license_activate_post(
        self, body: ActivateRequest | ActivateRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActivateResponse:
        """Issue a Falcon-signed activation token for an atb-zkp-service operator.

        The returned token must be verified by the container against the AlgoVoi license public key before the service
        will start. Tokens are bound to the operator's DID and nonce — replay of a stolen token fails nonce validation
        on the container side.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(self._with_raw_response.activate_atb_license_activate_post(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AtbLicenseWithRawResponse:
        return self._with_raw_response


class AsyncAtbLicense:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncAtbLicenseWithRawResponse(client, server)

    async def activate_atb_license_activate_post(
        self, body: ActivateRequest | ActivateRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActivateResponse:
        """Issue a Falcon-signed activation token for an atb-zkp-service operator.

        The returned token must be verified by the container against the AlgoVoi license public key before the service
        will start. Tokens are bound to the operator's DID and nonce — replay of a stolen token fails nonce validation
        on the container side.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.activate_atb_license_activate_post(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAtbLicenseWithRawResponse:
        return self._with_raw_response


class AtbLicenseWithRawResponse(BaseRawResponse[RawClient, Server]):
    def activate_atb_license_activate_post(
        self, body: ActivateRequest | ActivateRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActivateResponse, ActivateAtbLicenseActivatePostErrorBody]:
        """Issue a Falcon-signed activation token for an atb-zkp-service operator.

        The returned token must be verified by the container against the AlgoVoi license public key before the service
        will start. Tokens are bound to the operator's DID and nonce — replay of a stolen token fails nonce validation
        on the container side.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/atb/license/activate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ActivateRequest | ActivateRequestDict](body),
            decoder=json_decoder[ActivateResponse],
            error_mapper=activate_atb_license_activate_post_error_mapper,
            request_options=request_options,
        )


class AsyncAtbLicenseWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def activate_atb_license_activate_post(
        self, body: ActivateRequest | ActivateRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActivateResponse, ActivateAtbLicenseActivatePostErrorBody]:
        """Issue a Falcon-signed activation token for an atb-zkp-service operator.

        The returned token must be verified by the container against the AlgoVoi license public key before the service
        will start. Tokens are bound to the operator's DID and nonce — replay of a stolen token fails nonce validation
        on the container side.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/atb/license/activate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ActivateRequest | ActivateRequestDict](body),
            decoder=async_json_decoder[ActivateResponse],
            error_mapper=activate_atb_license_activate_post_error_mapper,
            request_options=request_options,
        )
