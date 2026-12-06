from __future__ import annotations

from typing import Any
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
from ..errors.suite_store_activate_suite_store_order_token_activate_post_error import (
    SuiteStoreActivateSuiteStoreOrderTokenActivatePostErrorBody,
    suite_store_activate_suite_store_order_token_activate_post_error_mapper,
)
from ..errors.suite_store_checkout_suite_store_checkout_post_error import (
    SuiteStoreCheckoutSuiteStoreCheckoutPostErrorBody,
    suite_store_checkout_suite_store_checkout_post_error_mapper,
)
from ..errors.suite_store_order_status_suite_store_order_token_status_get_error import (
    SuiteStoreOrderStatusSuiteStoreOrderTokenStatusGetErrorBody,
    suite_store_order_status_suite_store_order_token_status_get_error_mapper,
)
from ..errors.suite_store_settled_suite_store_settled_post_error import (
    SuiteStoreSettledSuiteStoreSettledPostErrorBody,
    suite_store_settled_suite_store_settled_post_error_mapper,
)
from ..models.activate_body import ActivateBody, ActivateBodyDict
from ..models.checkout_body import CheckoutBody, CheckoutBodyDict
from ..server.server import Server


class SuiteStore:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = SuiteStoreWithRawResponse(client, server)

    def suite_store_activate_suite_store_order_token_activate_post(
        self, token: str, body: ActivateBody | ActivateBodyDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Bind a paid Agent Mesh entitlement to its holder's agent DIDs and mint the licence.

        The mesh settles only for a PARTY to a transaction, so the licence must name its holder. We cannot know that at
        checkout, hence this step.

        Binding is near-permanent by design. Same DIDs => idempotent (re-fetch your licence). Different DIDs => a
        rebind, allowed only once every REBIND_COOLDOWN (see the constant): rare enough that no one can rebind
        per-counterparty to run a rail, frequent enough to rescue a lost key. A rebind re-mints the licence bound to the
        new DIDs under a fresh fulfilment ref and supersedes the old one in our records. The old licence is
        offline-verifiable, so this cannot claw back a *stolen* key already in another party's hands — it restores
        control after a genuine loss.

        The read-then-write runs under SELECT … FOR UPDATE. Without that row lock two concurrent activations could both
        observe "not yet bound" and both mint, quietly defeating the whole control (a TOCTOU race). The lock is
        load-bearing security, not an optimisation.

        Args:
            token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.suite_store_activate_suite_store_order_token_activate_post(
                token, body, request_options=request_options
            ),
        )

    def suite_store_checkout_suite_store_checkout_post(
        self, body: CheckoutBody | CheckoutBodyDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Create a hosted-checkout payment link + a pending order keyed by the link token.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.suite_store_checkout_suite_store_checkout_post(
                body, request_options=request_options
            ),
        )

    def suite_store_order_status_suite_store_order_token_status_get(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``GET`` request.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.suite_store_order_status_suite_store_order_token_status_get(
                token, request_options=request_options
            ),
        )

    def suite_store_settled_suite_store_settled_post(
        self, *, x_algovoi_signature: str | None = "", request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Inbound settlement webhook. Verify HMAC → fulfil → cache + email. Idempotent.

        Returns 200 once fulfilled (or already fulfilled / not-a-suite-order); 5xx on fulfilment failure so the outbound
        dispatcher redelivers with backoff.

        Args:
            x_algovoi_signature: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.suite_store_settled_suite_store_settled_post(
                x_algovoi_signature=x_algovoi_signature, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> SuiteStoreWithRawResponse:
        return self._with_raw_response


class AsyncSuiteStore:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncSuiteStoreWithRawResponse(client, server)

    async def suite_store_activate_suite_store_order_token_activate_post(
        self,
        token: str,
        body: ActivateBody | ActivateBodyDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Bind a paid Agent Mesh entitlement to its holder's agent DIDs and mint the licence.

        The mesh settles only for a PARTY to a transaction, so the licence must name its holder. We cannot know that at
        checkout, hence this step.

        Binding is near-permanent by design. Same DIDs => idempotent (re-fetch your licence). Different DIDs => a
        rebind, allowed only once every REBIND_COOLDOWN (see the constant): rare enough that no one can rebind
        per-counterparty to run a rail, frequent enough to rescue a lost key. A rebind re-mints the licence bound to the
        new DIDs under a fresh fulfilment ref and supersedes the old one in our records. The old licence is
        offline-verifiable, so this cannot claw back a *stolen* key already in another party's hands — it restores
        control after a genuine loss.

        The read-then-write runs under SELECT … FOR UPDATE. Without that row lock two concurrent activations could both
        observe "not yet bound" and both mint, quietly defeating the whole control (a TOCTOU race). The lock is
        load-bearing security, not an optimisation.

        Args:
            token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.suite_store_activate_suite_store_order_token_activate_post(
                token, body, request_options=request_options
            ),
        )

    async def suite_store_checkout_suite_store_checkout_post(
        self, body: CheckoutBody | CheckoutBodyDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Create a hosted-checkout payment link + a pending order keyed by the link token.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.suite_store_checkout_suite_store_checkout_post(
                body, request_options=request_options
            ),
        )

    async def suite_store_order_status_suite_store_order_token_status_get(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``GET`` request.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.suite_store_order_status_suite_store_order_token_status_get(
                token, request_options=request_options
            ),
        )

    async def suite_store_settled_suite_store_settled_post(
        self, *, x_algovoi_signature: str | None = "", request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Inbound settlement webhook. Verify HMAC → fulfil → cache + email. Idempotent.

        Returns 200 once fulfilled (or already fulfilled / not-a-suite-order); 5xx on fulfilment failure so the outbound
        dispatcher redelivers with backoff.

        Args:
            x_algovoi_signature: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.suite_store_settled_suite_store_settled_post(
                x_algovoi_signature=x_algovoi_signature, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSuiteStoreWithRawResponse:
        return self._with_raw_response


class SuiteStoreWithRawResponse(BaseRawResponse[RawClient, Server]):
    def suite_store_activate_suite_store_order_token_activate_post(
        self, token: str, body: ActivateBody | ActivateBodyDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, SuiteStoreActivateSuiteStoreOrderTokenActivatePostErrorBody]:
        """Bind a paid Agent Mesh entitlement to its holder's agent DIDs and mint the licence.

        The mesh settles only for a PARTY to a transaction, so the licence must name its holder. We cannot know that at
        checkout, hence this step.

        Binding is near-permanent by design. Same DIDs => idempotent (re-fetch your licence). Different DIDs => a
        rebind, allowed only once every REBIND_COOLDOWN (see the constant): rare enough that no one can rebind
        per-counterparty to run a rail, frequent enough to rescue a lost key. A rebind re-mints the licence bound to the
        new DIDs under a fresh fulfilment ref and supersedes the old one in our records. The old licence is
        offline-verifiable, so this cannot claw back a *stolen* key already in another party's hands — it restores
        control after a genuine loss.

        The read-then-write runs under SELECT … FOR UPDATE. Without that row lock two concurrent activations could both
        observe "not yet bound" and both mint, quietly defeating the whole control (a TOCTOU race). The lock is
        load-bearing security, not an optimisation.

        Args:
            token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/suite-store/order/{token}/activate"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ActivateBody | ActivateBodyDict](body),
            decoder=json_decoder[Any],
            error_mapper=suite_store_activate_suite_store_order_token_activate_post_error_mapper,
            request_options=request_options,
        )

    def suite_store_checkout_suite_store_checkout_post(
        self, body: CheckoutBody | CheckoutBodyDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, SuiteStoreCheckoutSuiteStoreCheckoutPostErrorBody]:
        """Create a hosted-checkout payment link + a pending order keyed by the link token.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/suite-store/checkout"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CheckoutBody | CheckoutBodyDict](body),
            decoder=json_decoder[Any],
            error_mapper=suite_store_checkout_suite_store_checkout_post_error_mapper,
            request_options=request_options,
        )

    def suite_store_order_status_suite_store_order_token_status_get(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, SuiteStoreOrderStatusSuiteStoreOrderTokenStatusGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/suite-store/order/{token}/status"),
            path_params=[param[str]("token", token)],
            decoder=json_decoder[Any],
            error_mapper=suite_store_order_status_suite_store_order_token_status_get_error_mapper,
            request_options=request_options,
        )

    def suite_store_settled_suite_store_settled_post(
        self, *, x_algovoi_signature: str | None = "", request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, SuiteStoreSettledSuiteStoreSettledPostErrorBody]:
        """Inbound settlement webhook. Verify HMAC → fulfil → cache + email. Idempotent.

        Returns 200 once fulfilled (or already fulfilled / not-a-suite-order); 5xx on fulfilment failure so the outbound
        dispatcher redelivers with backoff.

        Args:
            x_algovoi_signature: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/suite-store/settled"),
            headers=[
                param[str | None]("x-algovoi-signature", x_algovoi_signature),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=json_decoder[Any],
            error_mapper=suite_store_settled_suite_store_settled_post_error_mapper,
            request_options=request_options,
        )


class AsyncSuiteStoreWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def suite_store_activate_suite_store_order_token_activate_post(
        self,
        token: str,
        body: ActivateBody | ActivateBodyDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, SuiteStoreActivateSuiteStoreOrderTokenActivatePostErrorBody]:
        """Bind a paid Agent Mesh entitlement to its holder's agent DIDs and mint the licence.

        The mesh settles only for a PARTY to a transaction, so the licence must name its holder. We cannot know that at
        checkout, hence this step.

        Binding is near-permanent by design. Same DIDs => idempotent (re-fetch your licence). Different DIDs => a
        rebind, allowed only once every REBIND_COOLDOWN (see the constant): rare enough that no one can rebind
        per-counterparty to run a rail, frequent enough to rescue a lost key. A rebind re-mints the licence bound to the
        new DIDs under a fresh fulfilment ref and supersedes the old one in our records. The old licence is
        offline-verifiable, so this cannot claw back a *stolen* key already in another party's hands — it restores
        control after a genuine loss.

        The read-then-write runs under SELECT … FOR UPDATE. Without that row lock two concurrent activations could both
        observe "not yet bound" and both mint, quietly defeating the whole control (a TOCTOU race). The lock is
        load-bearing security, not an optimisation.

        Args:
            token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/suite-store/order/{token}/activate"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ActivateBody | ActivateBodyDict](body),
            decoder=async_json_decoder[Any],
            error_mapper=suite_store_activate_suite_store_order_token_activate_post_error_mapper,
            request_options=request_options,
        )

    async def suite_store_checkout_suite_store_checkout_post(
        self, body: CheckoutBody | CheckoutBodyDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, SuiteStoreCheckoutSuiteStoreCheckoutPostErrorBody]:
        """Create a hosted-checkout payment link + a pending order keyed by the link token.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/suite-store/checkout"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CheckoutBody | CheckoutBodyDict](body),
            decoder=async_json_decoder[Any],
            error_mapper=suite_store_checkout_suite_store_checkout_post_error_mapper,
            request_options=request_options,
        )

    async def suite_store_order_status_suite_store_order_token_status_get(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, SuiteStoreOrderStatusSuiteStoreOrderTokenStatusGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/suite-store/order/{token}/status"),
            path_params=[param[str]("token", token)],
            decoder=async_json_decoder[Any],
            error_mapper=suite_store_order_status_suite_store_order_token_status_get_error_mapper,
            request_options=request_options,
        )

    async def suite_store_settled_suite_store_settled_post(
        self, *, x_algovoi_signature: str | None = "", request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, SuiteStoreSettledSuiteStoreSettledPostErrorBody]:
        """Inbound settlement webhook. Verify HMAC → fulfil → cache + email. Idempotent.

        Returns 200 once fulfilled (or already fulfilled / not-a-suite-order); 5xx on fulfilment failure so the outbound
        dispatcher redelivers with backoff.

        Args:
            x_algovoi_signature: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/suite-store/settled"),
            headers=[
                param[str | None]("x-algovoi-signature", x_algovoi_signature),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_json_decoder[Any],
            error_mapper=suite_store_settled_suite_store_settled_post_error_mapper,
            request_options=request_options,
        )
