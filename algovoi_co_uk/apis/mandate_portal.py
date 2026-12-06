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
from ..errors.get_mandate_portal_mandate_portal_mandate_id_get_error import (
    GetMandatePortalMandatePortalMandateIdGetErrorBody,
    get_mandate_portal_mandate_portal_mandate_id_get_error_mapper,
)
from ..errors.portal_topup_capture_mandate_portal_mandate_id_topup_capture_post_error import (
    PortalTopupCaptureMandatePortalMandateIdTopupCapturePostErrorBody,
    portal_topup_capture_mandate_portal_mandate_id_topup_capture_post_error_mapper,
)
from ..errors.portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post_error import (
    PortalTopupInitiateMandatePortalMandateIdTopupInitiatePostErrorBody,
    portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post_error_mapper,
)
from ..models.mandate_portal_response import MandatePortalResponse
from ..models.topup_capture_response import TopupCaptureResponse
from ..models.topup_initiate_request import TopupInitiateRequest, TopupInitiateRequestDict
from ..models.topup_initiate_response import TopupInitiateResponse
from ..server.server import Server


class MandatePortal:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = MandatePortalWithRawResponse(client, server)

    def get_mandate_portal_mandate_portal_mandate_id_get(
        self,
        mandate_id: UUID,
        *,
        include_token: bool | None = True,
        tenant_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MandatePortalResponse:
        """Load public portal view for a mandate.

        Returns balance, status, JWT token (if active), and last 10 charges. The mandate_id is the user's credential —
        treat it like an account number.

        Args:
            mandate_id: Value sent with the request.
            include_token: Include JWT token in response
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.get_mandate_portal_mandate_portal_mandate_id_get(
                mandate_id, include_token=include_token, tenant_id=tenant_id, request_options=request_options
            ),
        )

    def portal_topup_capture_mandate_portal_mandate_id_topup_capture_post(
        self,
        mandate_id: UUID,
        token: str,
        *,
        tenant_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TopupCaptureResponse:
        """Capture a PayPal payment after buyer approval.

        Idempotent — safe to call again if the first attempt timed out.

        Args:
            mandate_id: Value sent with the request.
            token: PayPal order token
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.portal_topup_capture_mandate_portal_mandate_id_topup_capture_post(
                mandate_id, token, tenant_id=tenant_id, request_options=request_options
            ),
        )

    def portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post(
        self,
        mandate_id: UUID,
        body: TopupInitiateRequest | TopupInitiateRequestDict,
        *,
        tenant_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TopupInitiateResponse:
        """Initiate a PayPal top-up for a mandate.

        Returns an approval_url — redirect the user's browser there. After approval, PayPal redirects to return_url with
        ?token=. Then call POST /topup/capture with that token.

        Args:
            mandate_id: Value sent with the request.
            body: The request body.
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post(
                mandate_id, body, tenant_id=tenant_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> MandatePortalWithRawResponse:
        return self._with_raw_response


class AsyncMandatePortal:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncMandatePortalWithRawResponse(client, server)

    async def get_mandate_portal_mandate_portal_mandate_id_get(
        self,
        mandate_id: UUID,
        *,
        include_token: bool | None = True,
        tenant_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MandatePortalResponse:
        """Load public portal view for a mandate.

        Returns balance, status, JWT token (if active), and last 10 charges. The mandate_id is the user's credential —
        treat it like an account number.

        Args:
            mandate_id: Value sent with the request.
            include_token: Include JWT token in response
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_mandate_portal_mandate_portal_mandate_id_get(
                mandate_id, include_token=include_token, tenant_id=tenant_id, request_options=request_options
            ),
        )

    async def portal_topup_capture_mandate_portal_mandate_id_topup_capture_post(
        self,
        mandate_id: UUID,
        token: str,
        *,
        tenant_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TopupCaptureResponse:
        """Capture a PayPal payment after buyer approval.

        Idempotent — safe to call again if the first attempt timed out.

        Args:
            mandate_id: Value sent with the request.
            token: PayPal order token
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.portal_topup_capture_mandate_portal_mandate_id_topup_capture_post(
                mandate_id, token, tenant_id=tenant_id, request_options=request_options
            ),
        )

    async def portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post(
        self,
        mandate_id: UUID,
        body: TopupInitiateRequest | TopupInitiateRequestDict,
        *,
        tenant_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TopupInitiateResponse:
        """Initiate a PayPal top-up for a mandate.

        Returns an approval_url — redirect the user's browser there. After approval, PayPal redirects to return_url with
        ?token=. Then call POST /topup/capture with that token.

        Args:
            mandate_id: Value sent with the request.
            body: The request body.
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post(
                mandate_id, body, tenant_id=tenant_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMandatePortalWithRawResponse:
        return self._with_raw_response


class MandatePortalWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_mandate_portal_mandate_portal_mandate_id_get(
        self,
        mandate_id: UUID,
        *,
        include_token: bool | None = True,
        tenant_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MandatePortalResponse, GetMandatePortalMandatePortalMandateIdGetErrorBody]:
        """Load public portal view for a mandate.

        Returns balance, status, JWT token (if active), and last 10 charges. The mandate_id is the user's credential —
        treat it like an account number.

        Args:
            mandate_id: Value sent with the request.
            include_token: Include JWT token in response
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/mandate/portal/{mandate_id}"),
            path_params=[param[UUID]("mandate_id", mandate_id)],
            query_params=[
                param[bool | None]("include_token", include_token),
                param[UUID | None]("tenant_id", tenant_id),
            ],
            decoder=json_decoder[MandatePortalResponse],
            error_mapper=get_mandate_portal_mandate_portal_mandate_id_get_error_mapper,
            request_options=request_options,
        )

    def portal_topup_capture_mandate_portal_mandate_id_topup_capture_post(
        self,
        mandate_id: UUID,
        token: str,
        *,
        tenant_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TopupCaptureResponse, PortalTopupCaptureMandatePortalMandateIdTopupCapturePostErrorBody]:
        """Capture a PayPal payment after buyer approval.

        Idempotent — safe to call again if the first attempt timed out.

        Args:
            mandate_id: Value sent with the request.
            token: PayPal order token
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/mandate/portal/{mandate_id}/topup/capture"),
            path_params=[param[UUID]("mandate_id", mandate_id)],
            query_params=[param[str]("token", token), param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[TopupCaptureResponse],
            error_mapper=portal_topup_capture_mandate_portal_mandate_id_topup_capture_post_error_mapper,
            request_options=request_options,
        )

    def portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post(
        self,
        mandate_id: UUID,
        body: TopupInitiateRequest | TopupInitiateRequestDict,
        *,
        tenant_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TopupInitiateResponse, PortalTopupInitiateMandatePortalMandateIdTopupInitiatePostErrorBody]:
        """Initiate a PayPal top-up for a mandate.

        Returns an approval_url — redirect the user's browser there. After approval, PayPal redirects to return_url with
        ?token=. Then call POST /topup/capture with that token.

        Args:
            mandate_id: Value sent with the request.
            body: The request body.
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/mandate/portal/{mandate_id}/topup/initiate"),
            path_params=[param[UUID]("mandate_id", mandate_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TopupInitiateRequest | TopupInitiateRequestDict](body),
            decoder=json_decoder[TopupInitiateResponse],
            error_mapper=portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post_error_mapper,
            request_options=request_options,
        )


class AsyncMandatePortalWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_mandate_portal_mandate_portal_mandate_id_get(
        self,
        mandate_id: UUID,
        *,
        include_token: bool | None = True,
        tenant_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MandatePortalResponse, GetMandatePortalMandatePortalMandateIdGetErrorBody]:
        """Load public portal view for a mandate.

        Returns balance, status, JWT token (if active), and last 10 charges. The mandate_id is the user's credential —
        treat it like an account number.

        Args:
            mandate_id: Value sent with the request.
            include_token: Include JWT token in response
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/mandate/portal/{mandate_id}"),
            path_params=[param[UUID]("mandate_id", mandate_id)],
            query_params=[
                param[bool | None]("include_token", include_token),
                param[UUID | None]("tenant_id", tenant_id),
            ],
            decoder=async_json_decoder[MandatePortalResponse],
            error_mapper=get_mandate_portal_mandate_portal_mandate_id_get_error_mapper,
            request_options=request_options,
        )

    async def portal_topup_capture_mandate_portal_mandate_id_topup_capture_post(
        self,
        mandate_id: UUID,
        token: str,
        *,
        tenant_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TopupCaptureResponse, PortalTopupCaptureMandatePortalMandateIdTopupCapturePostErrorBody]:
        """Capture a PayPal payment after buyer approval.

        Idempotent — safe to call again if the first attempt timed out.

        Args:
            mandate_id: Value sent with the request.
            token: PayPal order token
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/mandate/portal/{mandate_id}/topup/capture"),
            path_params=[param[UUID]("mandate_id", mandate_id)],
            query_params=[param[str]("token", token), param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[TopupCaptureResponse],
            error_mapper=portal_topup_capture_mandate_portal_mandate_id_topup_capture_post_error_mapper,
            request_options=request_options,
        )

    async def portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post(
        self,
        mandate_id: UUID,
        body: TopupInitiateRequest | TopupInitiateRequestDict,
        *,
        tenant_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TopupInitiateResponse, PortalTopupInitiateMandatePortalMandateIdTopupInitiatePostErrorBody]:
        """Initiate a PayPal top-up for a mandate.

        Returns an approval_url — redirect the user's browser there. After approval, PayPal redirects to return_url with
        ?token=. Then call POST /topup/capture with that token.

        Args:
            mandate_id: Value sent with the request.
            body: The request body.
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/mandate/portal/{mandate_id}/topup/initiate"),
            path_params=[param[UUID]("mandate_id", mandate_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TopupInitiateRequest | TopupInitiateRequestDict](body),
            decoder=async_json_decoder[TopupInitiateResponse],
            error_mapper=portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post_error_mapper,
            request_options=request_options,
        )
