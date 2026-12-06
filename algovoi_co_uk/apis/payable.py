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
from ..errors.negotiate_pay_v1_negotiate_post_error import (
    NegotiatePayV1NegotiatePostErrorBody,
    negotiate_pay_v1_negotiate_post_error_mapper,
)
from ..errors.pay_screen_url_pay_v1_screen_url_post_error import (
    PayScreenUrlPayV1ScreenUrlPostErrorBody,
    pay_screen_url_pay_v1_screen_url_post_error_mapper,
)
from ..errors.pay_verify_receipt_pay_v1_verify_receipt_post_error import (
    PayVerifyReceiptPayV1VerifyReceiptPostErrorBody,
    pay_verify_receipt_pay_v1_verify_receipt_post_error_mapper,
)
from ..errors.pay_verify_rfc9421_pay_v1_verify_rfc9421_post_error import (
    PayVerifyRfc9421PayV1VerifyRfc9421PostErrorBody,
    pay_verify_rfc9421_pay_v1_verify_rfc9421_post_error_mapper,
)
from ..models.negotiate_request import NegotiateRequest, NegotiateRequestDict
from ..models.payable_receipt_verify_request import PayableReceiptVerifyRequest, PayableReceiptVerifyRequestDict
from ..models.payable_rfc9421_verify_request import PayableRfc9421VerifyRequest, PayableRfc9421VerifyRequestDict
from ..models.payable_url_screen_request import PayableUrlScreenRequest, PayableUrlScreenRequestDict
from ..server.server import Server


class Payable:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = PayableWithRawResponse(client, server)

    def negotiate_capabilities_pay_v1_negotiate_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.negotiate_capabilities_pay_v1_negotiate_get(request_options=request_options)
        )

    def negotiate_pay_v1_negotiate_post(
        self, body: NegotiateRequest | NegotiateRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(self._with_raw_response.negotiate_pay_v1_negotiate_post(body, request_options=request_options))

    def pay_compliance_receipt_pay_v1_compliance_receipt_post(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.pay_compliance_receipt_pay_v1_compliance_receipt_post(
                request_options=request_options
            ),
        )

    def pay_screen_url_pay_v1_screen_url_post(
        self,
        body: PayableUrlScreenRequest | PayableUrlScreenRequestDict,
        *,
        x_payment: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            x_payment: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error Payment Required: strict x402 v2 challenge (accepts[]). ``error`` is ``dict[str,
                Any] | HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.pay_screen_url_pay_v1_screen_url_post(
                body, x_payment=x_payment, request_options=request_options
            ),
        )

    def pay_verify_receipt_pay_v1_verify_receipt_post(
        self,
        body: PayableReceiptVerifyRequest | PayableReceiptVerifyRequestDict,
        *,
        x_payment: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            x_payment: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error Payment Required: strict x402 v2 challenge (accepts[]). ``error`` is ``dict[str,
                Any] | HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.pay_verify_receipt_pay_v1_verify_receipt_post(
                body, x_payment=x_payment, request_options=request_options
            ),
        )

    def pay_verify_rfc9421_pay_v1_verify_rfc9421_post(
        self,
        body: PayableRfc9421VerifyRequest | PayableRfc9421VerifyRequestDict,
        *,
        x_payment: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            x_payment: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error Payment Required: strict x402 v2 challenge (accepts[]). ``error`` is ``dict[str,
                Any] | HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.pay_verify_rfc9421_pay_v1_verify_rfc9421_post(
                body, x_payment=x_payment, request_options=request_options
            ),
        )

    def payable_index_pay_v1_index_get(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.payable_index_pay_v1_index_get(request_options=request_options))

    def probe_compliance_pay_v1_compliance_receipt_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.probe_compliance_pay_v1_compliance_receipt_get(request_options=request_options)
        )

    def probe_receipt_pay_v1_verify_receipt_get(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.probe_receipt_pay_v1_verify_receipt_get(request_options=request_options))

    def probe_rfc9421_pay_v1_verify_rfc9421_get(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.probe_rfc9421_pay_v1_verify_rfc9421_get(request_options=request_options))

    def probe_url_screen_pay_v1_screen_url_get(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.probe_url_screen_pay_v1_screen_url_get(request_options=request_options))

    @property
    def with_raw_response(self) -> PayableWithRawResponse:
        return self._with_raw_response


class AsyncPayable:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncPayableWithRawResponse(client, server)

    async def negotiate_capabilities_pay_v1_negotiate_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.negotiate_capabilities_pay_v1_negotiate_get(request_options=request_options)
        )

    async def negotiate_pay_v1_negotiate_post(
        self, body: NegotiateRequest | NegotiateRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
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
            await self._with_raw_response.negotiate_pay_v1_negotiate_post(body, request_options=request_options)
        )

    async def pay_compliance_receipt_pay_v1_compliance_receipt_post(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.pay_compliance_receipt_pay_v1_compliance_receipt_post(
                request_options=request_options
            ),
        )

    async def pay_screen_url_pay_v1_screen_url_post(
        self,
        body: PayableUrlScreenRequest | PayableUrlScreenRequestDict,
        *,
        x_payment: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            x_payment: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error Payment Required: strict x402 v2 challenge (accepts[]). ``error`` is ``dict[str,
                Any] | HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.pay_screen_url_pay_v1_screen_url_post(
                body, x_payment=x_payment, request_options=request_options
            ),
        )

    async def pay_verify_receipt_pay_v1_verify_receipt_post(
        self,
        body: PayableReceiptVerifyRequest | PayableReceiptVerifyRequestDict,
        *,
        x_payment: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            x_payment: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error Payment Required: strict x402 v2 challenge (accepts[]). ``error`` is ``dict[str,
                Any] | HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.pay_verify_receipt_pay_v1_verify_receipt_post(
                body, x_payment=x_payment, request_options=request_options
            ),
        )

    async def pay_verify_rfc9421_pay_v1_verify_rfc9421_post(
        self,
        body: PayableRfc9421VerifyRequest | PayableRfc9421VerifyRequestDict,
        *,
        x_payment: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            x_payment: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error Payment Required: strict x402 v2 challenge (accepts[]). ``error`` is ``dict[str,
                Any] | HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.pay_verify_rfc9421_pay_v1_verify_rfc9421_post(
                body, x_payment=x_payment, request_options=request_options
            ),
        )

    async def payable_index_pay_v1_index_get(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Any:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.payable_index_pay_v1_index_get(request_options=request_options))

    async def probe_compliance_pay_v1_compliance_receipt_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.probe_compliance_pay_v1_compliance_receipt_get(
                request_options=request_options
            ),
        )

    async def probe_receipt_pay_v1_verify_receipt_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.probe_receipt_pay_v1_verify_receipt_get(request_options=request_options)
        )

    async def probe_rfc9421_pay_v1_verify_rfc9421_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.probe_rfc9421_pay_v1_verify_rfc9421_get(request_options=request_options)
        )

    async def probe_url_screen_pay_v1_screen_url_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.probe_url_screen_pay_v1_screen_url_get(request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPayableWithRawResponse:
        return self._with_raw_response


class PayableWithRawResponse(BaseRawResponse[RawClient, Server]):
    def negotiate_capabilities_pay_v1_negotiate_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/pay/v1/negotiate"),
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def negotiate_pay_v1_negotiate_post(
        self, body: NegotiateRequest | NegotiateRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, NegotiatePayV1NegotiatePostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/pay/v1/negotiate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[NegotiateRequest | NegotiateRequestDict](body),
            decoder=json_decoder[Any],
            error_mapper=negotiate_pay_v1_negotiate_post_error_mapper,
            request_options=request_options,
        )

    def pay_compliance_receipt_pay_v1_compliance_receipt_post(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/pay/v1/compliance/receipt"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def pay_screen_url_pay_v1_screen_url_post(
        self,
        body: PayableUrlScreenRequest | PayableUrlScreenRequestDict,
        *,
        x_payment: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, PayScreenUrlPayV1ScreenUrlPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            x_payment: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/pay/v1/screen/url"),
            headers=[param[str | None]("x-payment", x_payment), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PayableUrlScreenRequest | PayableUrlScreenRequestDict](body),
            decoder=json_decoder[Any],
            error_mapper=pay_screen_url_pay_v1_screen_url_post_error_mapper,
            request_options=request_options,
        )

    def pay_verify_receipt_pay_v1_verify_receipt_post(
        self,
        body: PayableReceiptVerifyRequest | PayableReceiptVerifyRequestDict,
        *,
        x_payment: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, PayVerifyReceiptPayV1VerifyReceiptPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            x_payment: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/pay/v1/verify/receipt"),
            headers=[param[str | None]("x-payment", x_payment), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PayableReceiptVerifyRequest | PayableReceiptVerifyRequestDict](body),
            decoder=json_decoder[Any],
            error_mapper=pay_verify_receipt_pay_v1_verify_receipt_post_error_mapper,
            request_options=request_options,
        )

    def pay_verify_rfc9421_pay_v1_verify_rfc9421_post(
        self,
        body: PayableRfc9421VerifyRequest | PayableRfc9421VerifyRequestDict,
        *,
        x_payment: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, PayVerifyRfc9421PayV1VerifyRfc9421PostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            x_payment: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/pay/v1/verify/rfc9421"),
            headers=[param[str | None]("x-payment", x_payment), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PayableRfc9421VerifyRequest | PayableRfc9421VerifyRequestDict](body),
            decoder=json_decoder[Any],
            error_mapper=pay_verify_rfc9421_pay_v1_verify_rfc9421_post_error_mapper,
            request_options=request_options,
        )

    def payable_index_pay_v1_index_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/pay/v1/index"),
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def probe_compliance_pay_v1_compliance_receipt_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/pay/v1/compliance/receipt"),
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def probe_receipt_pay_v1_verify_receipt_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/pay/v1/verify/receipt"),
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def probe_rfc9421_pay_v1_verify_rfc9421_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/pay/v1/verify/rfc9421"),
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def probe_url_screen_pay_v1_screen_url_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/pay/v1/screen/url"),
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncPayableWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def negotiate_capabilities_pay_v1_negotiate_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/pay/v1/negotiate"),
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def negotiate_pay_v1_negotiate_post(
        self, body: NegotiateRequest | NegotiateRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, NegotiatePayV1NegotiatePostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/pay/v1/negotiate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[NegotiateRequest | NegotiateRequestDict](body),
            decoder=async_json_decoder[Any],
            error_mapper=negotiate_pay_v1_negotiate_post_error_mapper,
            request_options=request_options,
        )

    async def pay_compliance_receipt_pay_v1_compliance_receipt_post(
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
            url_template=self._server.default("/pay/v1/compliance/receipt"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def pay_screen_url_pay_v1_screen_url_post(
        self,
        body: PayableUrlScreenRequest | PayableUrlScreenRequestDict,
        *,
        x_payment: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, PayScreenUrlPayV1ScreenUrlPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            x_payment: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/pay/v1/screen/url"),
            headers=[param[str | None]("x-payment", x_payment), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PayableUrlScreenRequest | PayableUrlScreenRequestDict](body),
            decoder=async_json_decoder[Any],
            error_mapper=pay_screen_url_pay_v1_screen_url_post_error_mapper,
            request_options=request_options,
        )

    async def pay_verify_receipt_pay_v1_verify_receipt_post(
        self,
        body: PayableReceiptVerifyRequest | PayableReceiptVerifyRequestDict,
        *,
        x_payment: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, PayVerifyReceiptPayV1VerifyReceiptPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            x_payment: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/pay/v1/verify/receipt"),
            headers=[param[str | None]("x-payment", x_payment), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PayableReceiptVerifyRequest | PayableReceiptVerifyRequestDict](body),
            decoder=async_json_decoder[Any],
            error_mapper=pay_verify_receipt_pay_v1_verify_receipt_post_error_mapper,
            request_options=request_options,
        )

    async def pay_verify_rfc9421_pay_v1_verify_rfc9421_post(
        self,
        body: PayableRfc9421VerifyRequest | PayableRfc9421VerifyRequestDict,
        *,
        x_payment: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, PayVerifyRfc9421PayV1VerifyRfc9421PostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            x_payment: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/pay/v1/verify/rfc9421"),
            headers=[param[str | None]("x-payment", x_payment), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PayableRfc9421VerifyRequest | PayableRfc9421VerifyRequestDict](body),
            decoder=async_json_decoder[Any],
            error_mapper=pay_verify_rfc9421_pay_v1_verify_rfc9421_post_error_mapper,
            request_options=request_options,
        )

    async def payable_index_pay_v1_index_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/pay/v1/index"),
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def probe_compliance_pay_v1_compliance_receipt_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/pay/v1/compliance/receipt"),
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def probe_receipt_pay_v1_verify_receipt_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/pay/v1/verify/receipt"),
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def probe_rfc9421_pay_v1_verify_rfc9421_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/pay/v1/verify/rfc9421"),
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def probe_url_screen_pay_v1_screen_url_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/pay/v1/screen/url"),
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
