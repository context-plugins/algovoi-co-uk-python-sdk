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
from ..errors.confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post_error import (
    ConfirmAuthorityEndpointV1RecurringAuthoritiesAuthorityIdConfirmPostErrorBody,
    confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post_error_mapper,
)
from ..errors.create_authority_endpoint_v1_recurring_authorities_post_error import (
    CreateAuthorityEndpointV1RecurringAuthoritiesPostErrorBody,
    create_authority_endpoint_v1_recurring_authorities_post_error_mapper,
)
from ..errors.get_authority_endpoint_v1_recurring_authorities_authority_id_get_error import (
    GetAuthorityEndpointV1RecurringAuthoritiesAuthorityIdGetErrorBody,
    get_authority_endpoint_v1_recurring_authorities_authority_id_get_error_mapper,
)
from ..errors.list_authorities_endpoint_v1_recurring_authorities_get_error import (
    ListAuthoritiesEndpointV1RecurringAuthoritiesGetErrorBody,
    list_authorities_endpoint_v1_recurring_authorities_get_error_mapper,
)
from ..errors.manual_pull_endpoint_v1_recurring_pulls_post_error import (
    ManualPullEndpointV1RecurringPullsPostErrorBody,
    manual_pull_endpoint_v1_recurring_pulls_post_error_mapper,
)
from ..errors.pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post_error import (
    PauseAuthorityEndpointV1RecurringAuthoritiesAuthorityIdPausePostErrorBody,
    pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post_error_mapper,
)
from ..errors.resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post_error import (
    ResumeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdResumePostErrorBody,
    resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post_error_mapper,
)
from ..errors.revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post_error import (
    RevokeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdRevokePostErrorBody,
    revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post_error_mapper,
)
from ..models.authority_confirm_request import AuthorityConfirmRequest, AuthorityConfirmRequestDict
from ..models.authority_create import AuthorityCreate, AuthorityCreateDict
from ..models.authority_create_response import AuthorityCreateResponse
from ..models.authority_response import AuthorityResponse
from ..models.authority_resume_request import AuthorityResumeRequest, AuthorityResumeRequestDict
from ..models.pull_create import PullCreate, PullCreateDict
from ..server.server import Server


class Recurring:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = RecurringWithRawResponse(client, server)

    def confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post(
        self,
        authority_id: UUID,
        body: AuthorityConfirmRequest | AuthorityConfirmRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AuthorityResponse:
        """Mark an authority active after on-chain landing.

        The tenant calls this once they (or the AlgoVoi widget) has confirmed the customer's signed transaction group
        landed on-chain. ``on_chain_address`` carries the chain-specific identifier (e.g. ``app:``).

        Args:
            authority_id: Value sent with the request.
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
            self._with_raw_response.confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post(
                authority_id,
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def create_authority_endpoint_v1_recurring_authorities_post(
        self,
        body: AuthorityCreate | AuthorityCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AuthorityCreateResponse:
        """Create a Tier 2 standing authority for an existing subscription.

        Returns the server-recorded authority (status='pending') plus the chain-specific payload the customer's wallet
        signs to land the on-chain authorisation. The AlgoVoi widget consumes the payload; the customer signs the
        6-action atomic group; AlgoVoi confirms the landing and a separate POST /confirm transitions to 'active'.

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
            self._with_raw_response.create_authority_endpoint_v1_recurring_authorities_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def get_authority_endpoint_v1_recurring_authorities_authority_id_get(
        self,
        authority_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AuthorityResponse:
        """Send a ``GET`` request.

        Args:
            authority_id: Value sent with the request.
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
            self._with_raw_response.get_authority_endpoint_v1_recurring_authorities_authority_id_get(
                authority_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def list_authorities_endpoint_v1_recurring_authorities_get(
        self,
        *,
        subscription_id: UUID | None = None,
        status: str | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[AuthorityResponse]:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
            status: Filter by status
            limit: Value sent with the request.
            offset: Value sent with the request.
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
            self._with_raw_response.list_authorities_endpoint_v1_recurring_authorities_get(
                subscription_id=subscription_id,
                status=status,
                limit=limit,
                offset=offset,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def manual_pull_endpoint_v1_recurring_pulls_post(
        self,
        body: PullCreate | PullCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AuthorityResponse:
        """Manually request a pull cycle. Returns the (unchanged) authority record.

        The actual chain-side pull submission is performed by the Sprint 1.5c cycle reaper (which this endpoint signals
        via setting ``next_cycle_due_at = now``). For 1.5b this endpoint validates the request shape and updates
        next_cycle_due_at; the reaper picks up on its next sweep.

        202 Accepted — the pull will execute on the reaper's next tick, not synchronously.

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
            self._with_raw_response.manual_pull_endpoint_v1_recurring_pulls_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post(
        self,
        authority_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AuthorityResponse:
        """Send a ``POST`` request.

        Args:
            authority_id: Value sent with the request.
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
            self._with_raw_response.pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post(
                authority_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post(
        self,
        authority_id: UUID,
        body: AuthorityResumeRequest | AuthorityResumeRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AuthorityResponse:
        """Send a ``POST`` request.

        Args:
            authority_id: Value sent with the request.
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
            self._with_raw_response.resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post(
                authority_id,
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post(
        self,
        authority_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AuthorityResponse:
        """Send a ``POST`` request.

        Args:
            authority_id: Value sent with the request.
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
            self._with_raw_response.revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post(
                authority_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> RecurringWithRawResponse:
        return self._with_raw_response


class AsyncRecurring:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncRecurringWithRawResponse(client, server)

    async def confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post(
        self,
        authority_id: UUID,
        body: AuthorityConfirmRequest | AuthorityConfirmRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AuthorityResponse:
        """Mark an authority active after on-chain landing.

        The tenant calls this once they (or the AlgoVoi widget) has confirmed the customer's signed transaction group
        landed on-chain. ``on_chain_address`` carries the chain-specific identifier (e.g. ``app:``).

        Args:
            authority_id: Value sent with the request.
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
            await self._with_raw_response.confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post(
                authority_id,
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def create_authority_endpoint_v1_recurring_authorities_post(
        self,
        body: AuthorityCreate | AuthorityCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AuthorityCreateResponse:
        """Create a Tier 2 standing authority for an existing subscription.

        Returns the server-recorded authority (status='pending') plus the chain-specific payload the customer's wallet
        signs to land the on-chain authorisation. The AlgoVoi widget consumes the payload; the customer signs the
        6-action atomic group; AlgoVoi confirms the landing and a separate POST /confirm transitions to 'active'.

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
            await self._with_raw_response.create_authority_endpoint_v1_recurring_authorities_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def get_authority_endpoint_v1_recurring_authorities_authority_id_get(
        self,
        authority_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AuthorityResponse:
        """Send a ``GET`` request.

        Args:
            authority_id: Value sent with the request.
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
            await self._with_raw_response.get_authority_endpoint_v1_recurring_authorities_authority_id_get(
                authority_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def list_authorities_endpoint_v1_recurring_authorities_get(
        self,
        *,
        subscription_id: UUID | None = None,
        status: str | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[AuthorityResponse]:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
            status: Filter by status
            limit: Value sent with the request.
            offset: Value sent with the request.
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
            await self._with_raw_response.list_authorities_endpoint_v1_recurring_authorities_get(
                subscription_id=subscription_id,
                status=status,
                limit=limit,
                offset=offset,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def manual_pull_endpoint_v1_recurring_pulls_post(
        self,
        body: PullCreate | PullCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AuthorityResponse:
        """Manually request a pull cycle. Returns the (unchanged) authority record.

        The actual chain-side pull submission is performed by the Sprint 1.5c cycle reaper (which this endpoint signals
        via setting ``next_cycle_due_at = now``). For 1.5b this endpoint validates the request shape and updates
        next_cycle_due_at; the reaper picks up on its next sweep.

        202 Accepted — the pull will execute on the reaper's next tick, not synchronously.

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
            await self._with_raw_response.manual_pull_endpoint_v1_recurring_pulls_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post(
        self,
        authority_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AuthorityResponse:
        """Send a ``POST`` request.

        Args:
            authority_id: Value sent with the request.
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
            await self._with_raw_response.pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post(
                authority_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post(
        self,
        authority_id: UUID,
        body: AuthorityResumeRequest | AuthorityResumeRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AuthorityResponse:
        """Send a ``POST`` request.

        Args:
            authority_id: Value sent with the request.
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
            await self._with_raw_response.resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post(
                authority_id,
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post(
        self,
        authority_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AuthorityResponse:
        """Send a ``POST`` request.

        Args:
            authority_id: Value sent with the request.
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
            await self._with_raw_response.revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post(
                authority_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRecurringWithRawResponse:
        return self._with_raw_response


class RecurringWithRawResponse(BaseRawResponse[RawClient, Server]):
    def confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post(
        self,
        authority_id: UUID,
        body: AuthorityConfirmRequest | AuthorityConfirmRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorityResponse, ConfirmAuthorityEndpointV1RecurringAuthoritiesAuthorityIdConfirmPostErrorBody]:
        """Mark an authority active after on-chain landing.

        The tenant calls this once they (or the AlgoVoi widget) has confirmed the customer's signed transaction group
        landed on-chain. ``on_chain_address`` carries the chain-specific identifier (e.g. ``app:``).

        Args:
            authority_id: Value sent with the request.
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
            url_template=self._server.default("/v1/recurring/authorities/{authority_id}/confirm"),
            path_params=[param[UUID]("authority_id", authority_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[AuthorityConfirmRequest | AuthorityConfirmRequestDict](body),
            decoder=json_decoder[AuthorityResponse],
            error_mapper=confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post_error_mapper,
            request_options=request_options,
        )

    def create_authority_endpoint_v1_recurring_authorities_post(
        self,
        body: AuthorityCreate | AuthorityCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorityCreateResponse, CreateAuthorityEndpointV1RecurringAuthoritiesPostErrorBody]:
        """Create a Tier 2 standing authority for an existing subscription.

        Returns the server-recorded authority (status='pending') plus the chain-specific payload the customer's wallet
        signs to land the on-chain authorisation. The AlgoVoi widget consumes the payload; the customer signs the
        6-action atomic group; AlgoVoi confirms the landing and a separate POST /confirm transitions to 'active'.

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
            url_template=self._server.default("/v1/recurring/authorities"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[AuthorityCreate | AuthorityCreateDict](body),
            decoder=json_decoder[AuthorityCreateResponse],
            error_mapper=create_authority_endpoint_v1_recurring_authorities_post_error_mapper,
            request_options=request_options,
        )

    def get_authority_endpoint_v1_recurring_authorities_authority_id_get(
        self,
        authority_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorityResponse, GetAuthorityEndpointV1RecurringAuthoritiesAuthorityIdGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            authority_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/recurring/authorities/{authority_id}"),
            path_params=[param[UUID]("authority_id", authority_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=json_decoder[AuthorityResponse],
            error_mapper=get_authority_endpoint_v1_recurring_authorities_authority_id_get_error_mapper,
            request_options=request_options,
        )

    def list_authorities_endpoint_v1_recurring_authorities_get(
        self,
        *,
        subscription_id: UUID | None = None,
        status: str | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[AuthorityResponse], ListAuthoritiesEndpointV1RecurringAuthoritiesGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
            status: Filter by status
            limit: Value sent with the request.
            offset: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/recurring/authorities"),
            query_params=[
                param[UUID | None]("subscription_id", subscription_id),
                param[str | None]("status", status),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[UUID | None]("tenant_id", tenant_id),
            ],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=json_decoder[list[AuthorityResponse]],
            error_mapper=list_authorities_endpoint_v1_recurring_authorities_get_error_mapper,
            request_options=request_options,
        )

    def manual_pull_endpoint_v1_recurring_pulls_post(
        self,
        body: PullCreate | PullCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorityResponse, ManualPullEndpointV1RecurringPullsPostErrorBody]:
        """Manually request a pull cycle. Returns the (unchanged) authority record.

        The actual chain-side pull submission is performed by the Sprint 1.5c cycle reaper (which this endpoint signals
        via setting ``next_cycle_due_at = now``). For 1.5b this endpoint validates the request shape and updates
        next_cycle_due_at; the reaper picks up on its next sweep.

        202 Accepted — the pull will execute on the reaper's next tick, not synchronously.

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
            url_template=self._server.default("/v1/recurring/pulls"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PullCreate | PullCreateDict](body),
            decoder=json_decoder[AuthorityResponse],
            error_mapper=manual_pull_endpoint_v1_recurring_pulls_post_error_mapper,
            request_options=request_options,
        )

    def pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post(
        self,
        authority_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorityResponse, PauseAuthorityEndpointV1RecurringAuthoritiesAuthorityIdPausePostErrorBody]:
        """Send a ``POST`` request.

        Args:
            authority_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/recurring/authorities/{authority_id}/pause"),
            path_params=[param[UUID]("authority_id", authority_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=json_decoder[AuthorityResponse],
            error_mapper=pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post_error_mapper,
            request_options=request_options,
        )

    def resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post(
        self,
        authority_id: UUID,
        body: AuthorityResumeRequest | AuthorityResumeRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorityResponse, ResumeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdResumePostErrorBody]:
        """Send a ``POST`` request.

        Args:
            authority_id: Value sent with the request.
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
            url_template=self._server.default("/v1/recurring/authorities/{authority_id}/resume"),
            path_params=[param[UUID]("authority_id", authority_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[AuthorityResumeRequest | AuthorityResumeRequestDict](body),
            decoder=json_decoder[AuthorityResponse],
            error_mapper=resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post_error_mapper,
            request_options=request_options,
        )

    def revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post(
        self,
        authority_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorityResponse, RevokeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdRevokePostErrorBody]:
        """Send a ``POST`` request.

        Args:
            authority_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/recurring/authorities/{authority_id}/revoke"),
            path_params=[param[UUID]("authority_id", authority_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=json_decoder[AuthorityResponse],
            error_mapper=revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post_error_mapper,
            request_options=request_options,
        )


class AsyncRecurringWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post(
        self,
        authority_id: UUID,
        body: AuthorityConfirmRequest | AuthorityConfirmRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorityResponse, ConfirmAuthorityEndpointV1RecurringAuthoritiesAuthorityIdConfirmPostErrorBody]:
        """Mark an authority active after on-chain landing.

        The tenant calls this once they (or the AlgoVoi widget) has confirmed the customer's signed transaction group
        landed on-chain. ``on_chain_address`` carries the chain-specific identifier (e.g. ``app:``).

        Args:
            authority_id: Value sent with the request.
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
            url_template=self._server.default("/v1/recurring/authorities/{authority_id}/confirm"),
            path_params=[param[UUID]("authority_id", authority_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[AuthorityConfirmRequest | AuthorityConfirmRequestDict](body),
            decoder=async_json_decoder[AuthorityResponse],
            error_mapper=confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post_error_mapper,
            request_options=request_options,
        )

    async def create_authority_endpoint_v1_recurring_authorities_post(
        self,
        body: AuthorityCreate | AuthorityCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorityCreateResponse, CreateAuthorityEndpointV1RecurringAuthoritiesPostErrorBody]:
        """Create a Tier 2 standing authority for an existing subscription.

        Returns the server-recorded authority (status='pending') plus the chain-specific payload the customer's wallet
        signs to land the on-chain authorisation. The AlgoVoi widget consumes the payload; the customer signs the
        6-action atomic group; AlgoVoi confirms the landing and a separate POST /confirm transitions to 'active'.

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
            url_template=self._server.default("/v1/recurring/authorities"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[AuthorityCreate | AuthorityCreateDict](body),
            decoder=async_json_decoder[AuthorityCreateResponse],
            error_mapper=create_authority_endpoint_v1_recurring_authorities_post_error_mapper,
            request_options=request_options,
        )

    async def get_authority_endpoint_v1_recurring_authorities_authority_id_get(
        self,
        authority_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorityResponse, GetAuthorityEndpointV1RecurringAuthoritiesAuthorityIdGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            authority_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/recurring/authorities/{authority_id}"),
            path_params=[param[UUID]("authority_id", authority_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[AuthorityResponse],
            error_mapper=get_authority_endpoint_v1_recurring_authorities_authority_id_get_error_mapper,
            request_options=request_options,
        )

    async def list_authorities_endpoint_v1_recurring_authorities_get(
        self,
        *,
        subscription_id: UUID | None = None,
        status: str | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[AuthorityResponse], ListAuthoritiesEndpointV1RecurringAuthoritiesGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            subscription_id: Value sent with the request.
            status: Filter by status
            limit: Value sent with the request.
            offset: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/recurring/authorities"),
            query_params=[
                param[UUID | None]("subscription_id", subscription_id),
                param[str | None]("status", status),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[UUID | None]("tenant_id", tenant_id),
            ],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[list[AuthorityResponse]],
            error_mapper=list_authorities_endpoint_v1_recurring_authorities_get_error_mapper,
            request_options=request_options,
        )

    async def manual_pull_endpoint_v1_recurring_pulls_post(
        self,
        body: PullCreate | PullCreateDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorityResponse, ManualPullEndpointV1RecurringPullsPostErrorBody]:
        """Manually request a pull cycle. Returns the (unchanged) authority record.

        The actual chain-side pull submission is performed by the Sprint 1.5c cycle reaper (which this endpoint signals
        via setting ``next_cycle_due_at = now``). For 1.5b this endpoint validates the request shape and updates
        next_cycle_due_at; the reaper picks up on its next sweep.

        202 Accepted — the pull will execute on the reaper's next tick, not synchronously.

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
            url_template=self._server.default("/v1/recurring/pulls"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PullCreate | PullCreateDict](body),
            decoder=async_json_decoder[AuthorityResponse],
            error_mapper=manual_pull_endpoint_v1_recurring_pulls_post_error_mapper,
            request_options=request_options,
        )

    async def pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post(
        self,
        authority_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorityResponse, PauseAuthorityEndpointV1RecurringAuthoritiesAuthorityIdPausePostErrorBody]:
        """Send a ``POST`` request.

        Args:
            authority_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/recurring/authorities/{authority_id}/pause"),
            path_params=[param[UUID]("authority_id", authority_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_json_decoder[AuthorityResponse],
            error_mapper=pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post_error_mapper,
            request_options=request_options,
        )

    async def resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post(
        self,
        authority_id: UUID,
        body: AuthorityResumeRequest | AuthorityResumeRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorityResponse, ResumeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdResumePostErrorBody]:
        """Send a ``POST`` request.

        Args:
            authority_id: Value sent with the request.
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
            url_template=self._server.default("/v1/recurring/authorities/{authority_id}/resume"),
            path_params=[param[UUID]("authority_id", authority_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[AuthorityResumeRequest | AuthorityResumeRequestDict](body),
            decoder=async_json_decoder[AuthorityResponse],
            error_mapper=resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post_error_mapper,
            request_options=request_options,
        )

    async def revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post(
        self,
        authority_id: UUID,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorityResponse, RevokeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdRevokePostErrorBody]:
        """Send a ``POST`` request.

        Args:
            authority_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/recurring/authorities/{authority_id}/revoke"),
            path_params=[param[UUID]("authority_id", authority_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_json_decoder[AuthorityResponse],
            error_mapper=revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post_error_mapper,
            request_options=request_options,
        )
