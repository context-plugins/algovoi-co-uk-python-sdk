from __future__ import annotations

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
from ..errors.ap2_verify_v1_ap2_verify_post_error import (
    Ap2VerifyV1Ap2VerifyPostErrorBody,
    ap2_verify_v1_ap2_verify_post_error_mapper,
)
from ..errors.confirm_payment_ap2_confirm_post_error import (
    ConfirmPaymentAp2ConfirmPostErrorBody,
    confirm_payment_ap2_confirm_post_error_mapper,
)
from ..errors.get_status_ap2_status_cart_id_get_error import (
    GetStatusAp2StatusCartIdGetErrorBody,
    get_status_ap2_status_cart_id_get_error_mapper,
)
from ..errors.initiate_payment_ap2_pay_post_error import (
    InitiatePaymentAp2PayPostErrorBody,
    initiate_payment_ap2_pay_post_error_mapper,
)
from ..errors.submit_cart_ap2_cart_post_error import (
    SubmitCartAp2CartPostErrorBody,
    submit_cart_ap2_cart_post_error_mapper,
)
from ..errors.submit_intent_ap2_intent_post_error import (
    SubmitIntentAp2IntentPostErrorBody,
    submit_intent_ap2_intent_post_error_mapper,
)
from ..models.ap2_cart_request import Ap2CartRequest, Ap2CartRequestDict
from ..models.ap2_cart_response import Ap2CartResponse
from ..models.ap2_confirm_request import Ap2ConfirmRequest, Ap2ConfirmRequestDict
from ..models.ap2_confirm_response import Ap2ConfirmResponse
from ..models.ap2_extensions_response import Ap2ExtensionsResponse
from ..models.ap2_intent_request import Ap2IntentRequest, Ap2IntentRequestDict
from ..models.ap2_intent_response import Ap2IntentResponse
from ..models.ap2_pay_request import Ap2PayRequest, Ap2PayRequestDict
from ..models.ap2_pay_response import Ap2PayResponse
from ..models.ap2_status_response import Ap2StatusResponse
from ..models.ap2_verify_request import Ap2VerifyRequest, Ap2VerifyRequestDict
from ..models.ap2_verify_response import Ap2VerifyResponse
from ..server.server import Server


class Ap2:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = Ap2WithRawResponse(client, server)

    def ap2_verify_v1_ap2_verify_post(
        self,
        body: Ap2VerifyRequest | Ap2VerifyRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Ap2VerifyResponse:
        """Verify an AP2 mandate credential submitted by a payer.

        The mandate dict must contain a ``signature`` field holding the JWT access token issued by POST /ap2/confirm.
        The gateway verifies the JWT signature, checks that the tenant_id claim matches the authenticated tenant, and
        confirms the token has not expired.

        Returns ``{"verified": true}`` on success.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.ap2_verify_v1_ap2_verify_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def confirm_payment_ap2_confirm_post(
        self,
        body: Ap2ConfirmRequest | Ap2ConfirmRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Ap2ConfirmResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.confirm_payment_ap2_confirm_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def get_status_ap2_status_cart_id_get(
        self,
        cart_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Ap2StatusResponse:
        """Send a ``GET`` request.

        Args:
            cart_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.get_status_ap2_status_cart_id_get(
                cart_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def initiate_payment_ap2_pay_post(
        self,
        body: Ap2PayRequest | Ap2PayRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Ap2PayResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.initiate_payment_ap2_pay_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def list_extensions_ap2_extensions_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> Ap2ExtensionsResponse:
        """Returns the AP2 extensions this gateway supports. Used by AP2 agents to discover available payment methods
        (e.g. AlgoVoi crypto rails) before constructing a CartMandate.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_extensions_ap2_extensions_get(request_options=request_options))

    def submit_cart_ap2_cart_post(
        self,
        body: Ap2CartRequest | Ap2CartRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Ap2CartResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.submit_cart_ap2_cart_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def submit_intent_ap2_intent_post(
        self,
        body: Ap2IntentRequest | Ap2IntentRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Ap2IntentResponse:
        """Receive an IntentMandate. If user_authorization is present (SD-JWT-VC), verification is deferred to /pay
        where it binds to specific cart and payment hashes — at /intent stage we have nothing concrete to bind to.

        Per spec: if intent is not user-signed, user_cart_confirmation_required MUST be True (otherwise the agent could
        shop unilaterally without consent).

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.submit_intent_ap2_intent_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> Ap2WithRawResponse:
        return self._with_raw_response


class AsyncAp2:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncAp2WithRawResponse(client, server)

    async def ap2_verify_v1_ap2_verify_post(
        self,
        body: Ap2VerifyRequest | Ap2VerifyRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Ap2VerifyResponse:
        """Verify an AP2 mandate credential submitted by a payer.

        The mandate dict must contain a ``signature`` field holding the JWT access token issued by POST /ap2/confirm.
        The gateway verifies the JWT signature, checks that the tenant_id claim matches the authenticated tenant, and
        confirms the token has not expired.

        Returns ``{"verified": true}`` on success.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.ap2_verify_v1_ap2_verify_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def confirm_payment_ap2_confirm_post(
        self,
        body: Ap2ConfirmRequest | Ap2ConfirmRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Ap2ConfirmResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.confirm_payment_ap2_confirm_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def get_status_ap2_status_cart_id_get(
        self,
        cart_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Ap2StatusResponse:
        """Send a ``GET`` request.

        Args:
            cart_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_status_ap2_status_cart_id_get(
                cart_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def initiate_payment_ap2_pay_post(
        self,
        body: Ap2PayRequest | Ap2PayRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Ap2PayResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.initiate_payment_ap2_pay_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def list_extensions_ap2_extensions_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Ap2ExtensionsResponse:
        """Returns the AP2 extensions this gateway supports. Used by AP2 agents to discover available payment methods
        (e.g. AlgoVoi crypto rails) before constructing a CartMandate.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_extensions_ap2_extensions_get(request_options=request_options))

    async def submit_cart_ap2_cart_post(
        self,
        body: Ap2CartRequest | Ap2CartRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Ap2CartResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.submit_cart_ap2_cart_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def submit_intent_ap2_intent_post(
        self,
        body: Ap2IntentRequest | Ap2IntentRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Ap2IntentResponse:
        """Receive an IntentMandate. If user_authorization is present (SD-JWT-VC), verification is deferred to /pay
        where it binds to specific cart and payment hashes — at /intent stage we have nothing concrete to bind to.

        Per spec: if intent is not user-signed, user_cart_confirmation_required MUST be True (otherwise the agent could
        shop unilaterally without consent).

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.submit_intent_ap2_intent_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAp2WithRawResponse:
        return self._with_raw_response


class Ap2WithRawResponse(BaseRawResponse[RawClient, Server]):
    def ap2_verify_v1_ap2_verify_post(
        self,
        body: Ap2VerifyRequest | Ap2VerifyRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Ap2VerifyResponse, Ap2VerifyV1Ap2VerifyPostErrorBody]:
        """Verify an AP2 mandate credential submitted by a payer.

        The mandate dict must contain a ``signature`` field holding the JWT access token issued by POST /ap2/confirm.
        The gateway verifies the JWT signature, checks that the tenant_id claim matches the authenticated tenant, and
        confirms the token has not expired.

        Returns ``{"verified": true}`` on success.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/ap2/verify"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Ap2VerifyRequest | Ap2VerifyRequestDict](body),
            decoder=json_decoder[Ap2VerifyResponse],
            error_mapper=ap2_verify_v1_ap2_verify_post_error_mapper,
            request_options=request_options,
        )

    def confirm_payment_ap2_confirm_post(
        self,
        body: Ap2ConfirmRequest | Ap2ConfirmRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Ap2ConfirmResponse, ConfirmPaymentAp2ConfirmPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ap2/confirm"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Ap2ConfirmRequest | Ap2ConfirmRequestDict](body),
            decoder=json_decoder[Ap2ConfirmResponse],
            error_mapper=confirm_payment_ap2_confirm_post_error_mapper,
            request_options=request_options,
        )

    def get_status_ap2_status_cart_id_get(
        self,
        cart_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Ap2StatusResponse, GetStatusAp2StatusCartIdGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            cart_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ap2/status/{cart_id}"),
            path_params=[param[str]("cart_id", cart_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=json_decoder[Ap2StatusResponse],
            error_mapper=get_status_ap2_status_cart_id_get_error_mapper,
            request_options=request_options,
        )

    def initiate_payment_ap2_pay_post(
        self,
        body: Ap2PayRequest | Ap2PayRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Ap2PayResponse, InitiatePaymentAp2PayPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ap2/pay"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Ap2PayRequest | Ap2PayRequestDict](body),
            decoder=json_decoder[Ap2PayResponse],
            error_mapper=initiate_payment_ap2_pay_post_error_mapper,
            request_options=request_options,
        )

    def list_extensions_ap2_extensions_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Ap2ExtensionsResponse, RawError]:
        """Returns the AP2 extensions this gateway supports. Used by AP2 agents to discover available payment methods
        (e.g. AlgoVoi crypto rails) before constructing a CartMandate.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ap2/extensions"),
            decoder=json_decoder[Ap2ExtensionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def submit_cart_ap2_cart_post(
        self,
        body: Ap2CartRequest | Ap2CartRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Ap2CartResponse, SubmitCartAp2CartPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ap2/cart"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Ap2CartRequest | Ap2CartRequestDict](body),
            decoder=json_decoder[Ap2CartResponse],
            error_mapper=submit_cart_ap2_cart_post_error_mapper,
            request_options=request_options,
        )

    def submit_intent_ap2_intent_post(
        self,
        body: Ap2IntentRequest | Ap2IntentRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Ap2IntentResponse, SubmitIntentAp2IntentPostErrorBody]:
        """Receive an IntentMandate. If user_authorization is present (SD-JWT-VC), verification is deferred to /pay
        where it binds to specific cart and payment hashes — at /intent stage we have nothing concrete to bind to.

        Per spec: if intent is not user-signed, user_cart_confirmation_required MUST be True (otherwise the agent could
        shop unilaterally without consent).

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ap2/intent"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Ap2IntentRequest | Ap2IntentRequestDict](body),
            decoder=json_decoder[Ap2IntentResponse],
            error_mapper=submit_intent_ap2_intent_post_error_mapper,
            request_options=request_options,
        )


class AsyncAp2WithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def ap2_verify_v1_ap2_verify_post(
        self,
        body: Ap2VerifyRequest | Ap2VerifyRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Ap2VerifyResponse, Ap2VerifyV1Ap2VerifyPostErrorBody]:
        """Verify an AP2 mandate credential submitted by a payer.

        The mandate dict must contain a ``signature`` field holding the JWT access token issued by POST /ap2/confirm.
        The gateway verifies the JWT signature, checks that the tenant_id claim matches the authenticated tenant, and
        confirms the token has not expired.

        Returns ``{"verified": true}`` on success.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/ap2/verify"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Ap2VerifyRequest | Ap2VerifyRequestDict](body),
            decoder=async_json_decoder[Ap2VerifyResponse],
            error_mapper=ap2_verify_v1_ap2_verify_post_error_mapper,
            request_options=request_options,
        )

    async def confirm_payment_ap2_confirm_post(
        self,
        body: Ap2ConfirmRequest | Ap2ConfirmRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Ap2ConfirmResponse, ConfirmPaymentAp2ConfirmPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ap2/confirm"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Ap2ConfirmRequest | Ap2ConfirmRequestDict](body),
            decoder=async_json_decoder[Ap2ConfirmResponse],
            error_mapper=confirm_payment_ap2_confirm_post_error_mapper,
            request_options=request_options,
        )

    async def get_status_ap2_status_cart_id_get(
        self,
        cart_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Ap2StatusResponse, GetStatusAp2StatusCartIdGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            cart_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ap2/status/{cart_id}"),
            path_params=[param[str]("cart_id", cart_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[Ap2StatusResponse],
            error_mapper=get_status_ap2_status_cart_id_get_error_mapper,
            request_options=request_options,
        )

    async def initiate_payment_ap2_pay_post(
        self,
        body: Ap2PayRequest | Ap2PayRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Ap2PayResponse, InitiatePaymentAp2PayPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ap2/pay"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Ap2PayRequest | Ap2PayRequestDict](body),
            decoder=async_json_decoder[Ap2PayResponse],
            error_mapper=initiate_payment_ap2_pay_post_error_mapper,
            request_options=request_options,
        )

    async def list_extensions_ap2_extensions_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Ap2ExtensionsResponse, RawError]:
        """Returns the AP2 extensions this gateway supports. Used by AP2 agents to discover available payment methods
        (e.g. AlgoVoi crypto rails) before constructing a CartMandate.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ap2/extensions"),
            decoder=async_json_decoder[Ap2ExtensionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def submit_cart_ap2_cart_post(
        self,
        body: Ap2CartRequest | Ap2CartRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Ap2CartResponse, SubmitCartAp2CartPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ap2/cart"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Ap2CartRequest | Ap2CartRequestDict](body),
            decoder=async_json_decoder[Ap2CartResponse],
            error_mapper=submit_cart_ap2_cart_post_error_mapper,
            request_options=request_options,
        )

    async def submit_intent_ap2_intent_post(
        self,
        body: Ap2IntentRequest | Ap2IntentRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Ap2IntentResponse, SubmitIntentAp2IntentPostErrorBody]:
        """Receive an IntentMandate. If user_authorization is present (SD-JWT-VC), verification is deferred to /pay
        where it binds to specific cart and payment hashes — at /intent stage we have nothing concrete to bind to.

        Per spec: if intent is not user-signed, user_cart_confirmation_required MUST be True (otherwise the agent could
        shop unilaterally without consent).

        Args:
            body: The request body.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ap2/intent"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Ap2IntentRequest | Ap2IntentRequestDict](body),
            decoder=async_json_decoder[Ap2IntentResponse],
            error_mapper=submit_intent_ap2_intent_post_error_mapper,
            request_options=request_options,
        )
