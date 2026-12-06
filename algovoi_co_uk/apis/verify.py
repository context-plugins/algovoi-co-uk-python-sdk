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
from ..errors.explain_verify_rfc9421_explain_post_error import (
    ExplainVerifyRfc9421ExplainPostErrorBody,
    explain_verify_rfc9421_explain_post_error_mapper,
)
from ..errors.mpp_verify_v1_verify_post_error import (
    MppVerifyV1VerifyPostErrorBody,
    mpp_verify_v1_verify_post_error_mapper,
)
from ..errors.sign_demo_verify_rfc9421_sign_post_error import (
    SignDemoVerifyRfc9421SignPostErrorBody,
    sign_demo_verify_rfc9421_sign_post_error_mapper,
)
from ..errors.verify_action_ref_verify_action_ref_post_error import (
    VerifyActionRefVerifyActionRefPostErrorBody,
    verify_action_ref_verify_action_ref_post_error_mapper,
)
from ..errors.verify_verify_rfc9421_post_error import (
    VerifyVerifyRfc9421PostErrorBody,
    verify_verify_rfc9421_post_error_mapper,
)
from ..models.action_ref_request import ActionRefRequest, ActionRefRequestDict
from ..models.action_ref_response import ActionRefResponse
from ..models.mpp_verify_request import MppVerifyRequest, MppVerifyRequestDict
from ..models.mpp_verify_response import MppVerifyResponse
from ..server.server import Server


class Verify:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = VerifyWithRawResponse(client, server)

    def action_ref_info_verify_action_ref_get(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Return the input schema and spec reference for the action_ref verifier.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.action_ref_info_verify_action_ref_get(request_options=request_options))

    def explain_verify_rfc9421_explain_post(
        self, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Debug a signed message: pass/fail PLUS why -- the exact canonical signing base, covered components, params, a
        Content-Digest recomputation, and human 'how to fix' notes. Free. This is the #1 thing agent builders asked us
        to ship. public_key_hex/did_key is optional; without it you still get the signing base.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.explain_verify_rfc9421_explain_post(body, request_options=request_options)
        )

    def mpp_verify_v1_verify_post(
        self,
        body: MppVerifyRequest | MppVerifyRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MppVerifyResponse:
        """Verify an on-chain payment transaction for the MPP adapter.

        The adapter submits the tx_id and network from the payer's credential; the gateway looks up the resource
        definition to get the expected amount and receiver, then delegates to the facilitator for on-chain confirmation.

        Returns a receipt JWT on success.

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
            self._with_raw_response.mpp_verify_v1_verify_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def rfc9421_info_verify_rfc9421_get(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Return the input schema and spec reference for the RFC 9421 verifier.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.rfc9421_info_verify_rfc9421_get(request_options=request_options))

    def sign_demo_verify_rfc9421_sign_post(
        self, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Known-good signer/playground: give raw request inputs, get a correctly-signed request + the signing base + an
        EPHEMERAL demo key to verify it with. NEVER send a private key — it signs with a fresh throwaway key so you can
        diff your own signer against a reference. Free.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(self._with_raw_response.sign_demo_verify_rfc9421_sign_post(body, request_options=request_options))

    def verify_action_ref_verify_action_ref_post(
        self, body: ActionRefRequest | ActionRefRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActionRefResponse:
        """Compute the canonical action_ref for the supplied payload.

        The canonical form is RFC 8785 JCS (keys sorted, no whitespace). The action_ref is SHA-256(canonical_bytes),
        lowercase hex.

        This is the same computation the AlgoVoi production stack applies before issuing a compliance receipt — any
        implementation that produces a different hash for the same input is non-conformant.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.verify_action_ref_verify_action_ref_post(body, request_options=request_options)
        )

    def verify_verify_post(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Verify an audit bundle.

        The request body MUST be JSON. The bundle is verified in-memory and the result is returned; nothing is
        persisted. If the bundle is signed and you want bundle_signature verified, pass the signing key in the
        ``X-Audit-Bundle-Key`` header; otherwise the signature step is skipped (the structural checks 1 and 2 still
        run).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.verify_verify_post(request_options=request_options))

    def verify_verify_rfc9421_post(
        self, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Verify a signed message offline. Caller supplies the envelope + the key they EXPECT the signer to hold
        (anchoring). Returns valid/errors -- never throws on a verification failure, only on a malformed request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(self._with_raw_response.verify_verify_rfc9421_post(body, request_options=request_options))

    @property
    def with_raw_response(self) -> VerifyWithRawResponse:
        return self._with_raw_response


class AsyncVerify:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncVerifyWithRawResponse(client, server)

    async def action_ref_info_verify_action_ref_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Return the input schema and spec reference for the action_ref verifier.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.action_ref_info_verify_action_ref_get(request_options=request_options)
        )

    async def explain_verify_rfc9421_explain_post(
        self, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Debug a signed message: pass/fail PLUS why -- the exact canonical signing base, covered components, params, a
        Content-Digest recomputation, and human 'how to fix' notes. Free. This is the #1 thing agent builders asked us
        to ship. public_key_hex/did_key is optional; without it you still get the signing base.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.explain_verify_rfc9421_explain_post(body, request_options=request_options)
        )

    async def mpp_verify_v1_verify_post(
        self,
        body: MppVerifyRequest | MppVerifyRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MppVerifyResponse:
        """Verify an on-chain payment transaction for the MPP adapter.

        The adapter submits the tx_id and network from the payer's credential; the gateway looks up the resource
        definition to get the expected amount and receiver, then delegates to the facilitator for on-chain confirmation.

        Returns a receipt JWT on success.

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
            await self._with_raw_response.mpp_verify_v1_verify_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def rfc9421_info_verify_rfc9421_get(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Any:
        """Return the input schema and spec reference for the RFC 9421 verifier.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.rfc9421_info_verify_rfc9421_get(request_options=request_options))

    async def sign_demo_verify_rfc9421_sign_post(
        self, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Known-good signer/playground: give raw request inputs, get a correctly-signed request + the signing base + an
        EPHEMERAL demo key to verify it with. NEVER send a private key — it signs with a fresh throwaway key so you can
        diff your own signer against a reference. Free.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.sign_demo_verify_rfc9421_sign_post(body, request_options=request_options)
        )

    async def verify_action_ref_verify_action_ref_post(
        self, body: ActionRefRequest | ActionRefRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActionRefResponse:
        """Compute the canonical action_ref for the supplied payload.

        The canonical form is RFC 8785 JCS (keys sorted, no whitespace). The action_ref is SHA-256(canonical_bytes),
        lowercase hex.

        This is the same computation the AlgoVoi production stack applies before issuing a compliance receipt — any
        implementation that produces a different hash for the same input is non-conformant.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.verify_action_ref_verify_action_ref_post(
                body, request_options=request_options
            ),
        )

    async def verify_verify_post(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Any:
        """Verify an audit bundle.

        The request body MUST be JSON. The bundle is verified in-memory and the result is returned; nothing is
        persisted. If the bundle is signed and you want bundle_signature verified, pass the signing key in the
        ``X-Audit-Bundle-Key`` header; otherwise the signature step is skipped (the structural checks 1 and 2 still
        run).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.verify_verify_post(request_options=request_options))

    async def verify_verify_rfc9421_post(
        self, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Verify a signed message offline. Caller supplies the envelope + the key they EXPECT the signer to hold
        (anchoring). Returns valid/errors -- never throws on a verification failure, only on a malformed request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(await self._with_raw_response.verify_verify_rfc9421_post(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncVerifyWithRawResponse:
        return self._with_raw_response


class VerifyWithRawResponse(BaseRawResponse[RawClient, Server]):
    def action_ref_info_verify_action_ref_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Return the input schema and spec reference for the action_ref verifier.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/verify/action-ref"),
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def explain_verify_rfc9421_explain_post(
        self, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ExplainVerifyRfc9421ExplainPostErrorBody]:
        """Debug a signed message: pass/fail PLUS why -- the exact canonical signing base, covered components, params, a
        Content-Digest recomputation, and human 'how to fix' notes. Free. This is the #1 thing agent builders asked us
        to ship. public_key_hex/did_key is optional; without it you still get the signing base.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/verify/rfc9421/explain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=explain_verify_rfc9421_explain_post_error_mapper,
            request_options=request_options,
        )

    def mpp_verify_v1_verify_post(
        self,
        body: MppVerifyRequest | MppVerifyRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MppVerifyResponse, MppVerifyV1VerifyPostErrorBody]:
        """Verify an on-chain payment transaction for the MPP adapter.

        The adapter submits the tx_id and network from the payer's credential; the gateway looks up the resource
        definition to get the expected amount and receiver, then delegates to the facilitator for on-chain confirmation.

        Returns a receipt JWT on success.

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
            url_template=self._server.default("/v1/verify"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[MppVerifyRequest | MppVerifyRequestDict](body),
            decoder=json_decoder[MppVerifyResponse],
            error_mapper=mpp_verify_v1_verify_post_error_mapper,
            request_options=request_options,
        )

    def rfc9421_info_verify_rfc9421_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Return the input schema and spec reference for the RFC 9421 verifier.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/verify/rfc9421"),
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def sign_demo_verify_rfc9421_sign_post(
        self, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SignDemoVerifyRfc9421SignPostErrorBody]:
        """Known-good signer/playground: give raw request inputs, get a correctly-signed request + the signing base + an
        EPHEMERAL demo key to verify it with. NEVER send a private key — it signs with a fresh throwaway key so you can
        diff your own signer against a reference. Free.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/verify/rfc9421/sign"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=sign_demo_verify_rfc9421_sign_post_error_mapper,
            request_options=request_options,
        )

    def verify_action_ref_verify_action_ref_post(
        self, body: ActionRefRequest | ActionRefRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActionRefResponse, VerifyActionRefVerifyActionRefPostErrorBody]:
        """Compute the canonical action_ref for the supplied payload.

        The canonical form is RFC 8785 JCS (keys sorted, no whitespace). The action_ref is SHA-256(canonical_bytes),
        lowercase hex.

        This is the same computation the AlgoVoi production stack applies before issuing a compliance receipt — any
        implementation that produces a different hash for the same input is non-conformant.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/verify/action-ref"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ActionRefRequest | ActionRefRequestDict](body),
            decoder=json_decoder[ActionRefResponse],
            error_mapper=verify_action_ref_verify_action_ref_post_error_mapper,
            request_options=request_options,
        )

    def verify_verify_post(self, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]:
        """Verify an audit bundle.

        The request body MUST be JSON. The bundle is verified in-memory and the result is returned; nothing is
        persisted. If the bundle is signed and you want bundle_signature verified, pass the signing key in the
        ``X-Audit-Bundle-Key`` header; otherwise the signature step is skipped (the structural checks 1 and 2 still
        run).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/verify"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def verify_verify_rfc9421_post(
        self, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], VerifyVerifyRfc9421PostErrorBody]:
        """Verify a signed message offline. Caller supplies the envelope + the key they EXPECT the signer to hold
        (anchoring). Returns valid/errors -- never throws on a verification failure, only on a malformed request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/verify/rfc9421"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=verify_verify_rfc9421_post_error_mapper,
            request_options=request_options,
        )


class AsyncVerifyWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def action_ref_info_verify_action_ref_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Return the input schema and spec reference for the action_ref verifier.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/verify/action-ref"),
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def explain_verify_rfc9421_explain_post(
        self, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ExplainVerifyRfc9421ExplainPostErrorBody]:
        """Debug a signed message: pass/fail PLUS why -- the exact canonical signing base, covered components, params, a
        Content-Digest recomputation, and human 'how to fix' notes. Free. This is the #1 thing agent builders asked us
        to ship. public_key_hex/did_key is optional; without it you still get the signing base.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/verify/rfc9421/explain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=explain_verify_rfc9421_explain_post_error_mapper,
            request_options=request_options,
        )

    async def mpp_verify_v1_verify_post(
        self,
        body: MppVerifyRequest | MppVerifyRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MppVerifyResponse, MppVerifyV1VerifyPostErrorBody]:
        """Verify an on-chain payment transaction for the MPP adapter.

        The adapter submits the tx_id and network from the payer's credential; the gateway looks up the resource
        definition to get the expected amount and receiver, then delegates to the facilitator for on-chain confirmation.

        Returns a receipt JWT on success.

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
            url_template=self._server.default("/v1/verify"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[MppVerifyRequest | MppVerifyRequestDict](body),
            decoder=async_json_decoder[MppVerifyResponse],
            error_mapper=mpp_verify_v1_verify_post_error_mapper,
            request_options=request_options,
        )

    async def rfc9421_info_verify_rfc9421_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Return the input schema and spec reference for the RFC 9421 verifier.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/verify/rfc9421"),
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def sign_demo_verify_rfc9421_sign_post(
        self, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SignDemoVerifyRfc9421SignPostErrorBody]:
        """Known-good signer/playground: give raw request inputs, get a correctly-signed request + the signing base + an
        EPHEMERAL demo key to verify it with. NEVER send a private key — it signs with a fresh throwaway key so you can
        diff your own signer against a reference. Free.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/verify/rfc9421/sign"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=sign_demo_verify_rfc9421_sign_post_error_mapper,
            request_options=request_options,
        )

    async def verify_action_ref_verify_action_ref_post(
        self, body: ActionRefRequest | ActionRefRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActionRefResponse, VerifyActionRefVerifyActionRefPostErrorBody]:
        """Compute the canonical action_ref for the supplied payload.

        The canonical form is RFC 8785 JCS (keys sorted, no whitespace). The action_ref is SHA-256(canonical_bytes),
        lowercase hex.

        This is the same computation the AlgoVoi production stack applies before issuing a compliance receipt — any
        implementation that produces a different hash for the same input is non-conformant.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/verify/action-ref"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ActionRefRequest | ActionRefRequestDict](body),
            decoder=async_json_decoder[ActionRefResponse],
            error_mapper=verify_action_ref_verify_action_ref_post_error_mapper,
            request_options=request_options,
        )

    async def verify_verify_post(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Verify an audit bundle.

        The request body MUST be JSON. The bundle is verified in-memory and the result is returned; nothing is
        persisted. If the bundle is signed and you want bundle_signature verified, pass the signing key in the
        ``X-Audit-Bundle-Key`` header; otherwise the signature step is skipped (the structural checks 1 and 2 still
        run).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/verify"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def verify_verify_rfc9421_post(
        self, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], VerifyVerifyRfc9421PostErrorBody]:
        """Verify a signed message offline. Caller supplies the envelope + the key they EXPECT the signer to hold
        (anchoring). Returns valid/errors -- never throws on a verification failure, only on a malformed request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/verify/rfc9421"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=verify_verify_rfc9421_post_error_mapper,
            request_options=request_options,
        )
