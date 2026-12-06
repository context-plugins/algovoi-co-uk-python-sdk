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
from ..errors.verify_receipt_post_v1_receipt_verify_post_error import (
    VerifyReceiptPostV1ReceiptVerifyPostErrorBody,
    verify_receipt_post_v1_receipt_verify_post_error_mapper,
)
from ..models.receipt_verify_request import ReceiptVerifyRequest, ReceiptVerifyRequestDict
from ..models.receipt_verify_response_algo_voi_payable_core_payable_identity_api import (
    ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApi,
)
from ..server.server import Server


class PayableIdentity:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = PayableIdentityWithRawResponse(client, server)

    def verify_receipt_post_v1_receipt_verify_post(
        self,
        body: ReceiptVerifyRequest | ReceiptVerifyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApi:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.verify_receipt_post_v1_receipt_verify_post(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> PayableIdentityWithRawResponse:
        return self._with_raw_response


class AsyncPayableIdentity:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncPayableIdentityWithRawResponse(client, server)

    async def verify_receipt_post_v1_receipt_verify_post(
        self,
        body: ReceiptVerifyRequest | ReceiptVerifyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApi:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.verify_receipt_post_v1_receipt_verify_post(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPayableIdentityWithRawResponse:
        return self._with_raw_response


class PayableIdentityWithRawResponse(BaseRawResponse[RawClient, Server]):
    def verify_receipt_post_v1_receipt_verify_post(
        self,
        body: ReceiptVerifyRequest | ReceiptVerifyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApi, VerifyReceiptPostV1ReceiptVerifyPostErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/receipt/verify"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReceiptVerifyRequest | ReceiptVerifyRequestDict](body),
            decoder=json_decoder[ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApi],
            error_mapper=verify_receipt_post_v1_receipt_verify_post_error_mapper,
            request_options=request_options,
        )


class AsyncPayableIdentityWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def verify_receipt_post_v1_receipt_verify_post(
        self,
        body: ReceiptVerifyRequest | ReceiptVerifyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApi, VerifyReceiptPostV1ReceiptVerifyPostErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/receipt/verify"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReceiptVerifyRequest | ReceiptVerifyRequestDict](body),
            decoder=async_json_decoder[ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApi],
            error_mapper=verify_receipt_post_v1_receipt_verify_post_error_mapper,
            request_options=request_options,
        )
