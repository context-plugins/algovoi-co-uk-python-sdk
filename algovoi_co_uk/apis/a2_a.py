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
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.a2_a_gibberlink_a2_a_gibberlink_post_error import (
    A2AGibberlinkA2AGibberlinkPostErrorBody,
    a2_a_gibberlink_a2_a_gibberlink_post_error_mapper,
)
from ..errors.a2_a_jsonrpc_a2_a_jsonrpc_post_error import (
    A2AJsonrpcA2AJsonrpcPostErrorBody,
    a2_a_jsonrpc_a2_a_jsonrpc_post_error_mapper,
)
from ..errors.cancel_task_tasks_task_id_cancel_post_error import (
    CancelTaskTasksTaskIdCancelPostErrorBody,
    cancel_task_tasks_task_id_cancel_post_error_mapper,
)
from ..errors.delete_tasks_by_task_id_push_notification_configs_by_config_id_error import (
    DeleteTasksByTaskIdPushNotificationConfigsByConfigIdErrorBody,
    delete_tasks_by_task_id_push_notification_configs_by_config_id_error_mapper,
)
from ..errors.extended_agent_card_extended_agent_card_get_error import (
    ExtendedAgentCardExtendedAgentCardGetErrorBody,
    extended_agent_card_extended_agent_card_get_error_mapper,
)
from ..errors.get_task_tasks_task_id_get_error import (
    GetTaskTasksTaskIdGetErrorBody,
    get_task_tasks_task_id_get_error_mapper,
)
from ..errors.get_tasks_by_task_id_push_notification_configs_error import (
    GetTasksByTaskIdPushNotificationConfigsErrorBody,
    get_tasks_by_task_id_push_notification_configs_error_mapper,
)
from ..errors.list_tasks_tasks_get_error import ListTasksTasksGetErrorBody, list_tasks_tasks_get_error_mapper
from ..errors.message_stream_message_stream_post_error import (
    MessageStreamMessageStreamPostErrorBody,
    message_stream_message_stream_post_error_mapper,
)
from ..errors.push_notification_config_tasks_task_id_push_notification_configs_config_id_get_error import (
    PushNotificationConfigTasksTaskIdPushNotificationConfigsConfigIdGetErrorBody,
    push_notification_config_tasks_task_id_push_notification_configs_config_id_get_error_mapper,
)
from ..errors.push_notification_config_tasks_task_id_push_notification_configs_post_error import (
    PushNotificationConfigTasksTaskIdPushNotificationConfigsPostErrorBody,
    push_notification_config_tasks_task_id_push_notification_configs_post_error_mapper,
)
from ..errors.send_message_message_send_post_error import (
    SendMessageMessageSendPostErrorBody,
    send_message_message_send_post_error_mapper,
)
from ..models.send_message_request import SendMessageRequest, SendMessageRequestDict
from ..server.server import Server


class A2A:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = A2AWithRawResponse(client, server)

    def scoped_auth_receipts_profile_ext_scoped_authorization_receipts_v1_head(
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
            self._with_raw_response.scoped_auth_receipts_profile_ext_scoped_authorization_receipts_v1_head(
                request_options=request_options
            ),
        )

    def a2a_a2a_post(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.a2a_a2a_post(request_options=request_options))

    def a2a_gibberlink_a2a_gibberlink_post(
        self, *, tenant_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.a2a_gibberlink_a2a_gibberlink_post(
                tenant_id=tenant_id, request_options=request_options
            ),
        )

    def a2a_hint_a2a_get(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """A GET probe gets a helpful pointer rather than a bare 405; the real transport is POST.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.a2a_hint_a2a_get(request_options=request_options))

    def a2a_jsonrpc_a2a_jsonrpc_post(
        self,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """A2A JSON-RPC 2.0 endpoint (advertised as the JSONRPC interface).

        Args:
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
            self._with_raw_response.a2a_jsonrpc_a2a_jsonrpc_post(
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def cancel_task_tasks_task_id_cancel_post(
        self,
        task_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Cancel a task. Since AlgoVoi tasks complete synchronously, only tasks in 'submitted' or 'working' state can
        be cancelled. Completed/failed tasks return TaskNotCancelable.

        Args:
            task_id: Value sent with the request.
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
            self._with_raw_response.cancel_task_tasks_task_id_cancel_post(
                task_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def delete_tasks_by_task_id_push_notification_configs_by_config_id(
        self,
        task_id: str,
        config_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Push notifications are not supported (capabilities.pushNotifications=false).

        Args:
            task_id: Value sent with the request.
            config_id: Value sent with the request.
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
            self._with_raw_response.delete_tasks_by_task_id_push_notification_configs_by_config_id(
                task_id,
                config_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def extended_agent_card_extended_agent_card_get(
        self,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Authenticated extended agent card. Returns the base card enriched with tenant-specific endpoint info.

        Args:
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
            self._with_raw_response.extended_agent_card_extended_agent_card_get(
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def get_tasks_by_task_id_push_notification_configs(
        self,
        task_id: str,
        *,
        config_id: str | None = None,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Push notifications are not supported (capabilities.pushNotifications=false).

        Args:
            task_id: Value sent with the request.
            config_id: Value sent with the request.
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
            self._with_raw_response.get_tasks_by_task_id_push_notification_configs(
                task_id,
                config_id=config_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def get_task_tasks_task_id_get(
        self,
        task_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Get the current state of a task by ID (serialized to the negotiated version).

        Args:
            task_id: Value sent with the request.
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
            self._with_raw_response.get_task_tasks_task_id_get(
                task_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def head_ext_scoped_authorization_receipts_v1(self, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Send a ``HEAD`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.head_ext_scoped_authorization_receipts_v1(request_options=request_options)
        )

    def list_tasks_tasks_get(
        self,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """List recent tasks for this session. Returns tasks from the in-process store (TTL 10 minutes), serialized to
        the negotiated A2A version.

        Args:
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
            self._with_raw_response.list_tasks_tasks_get(
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def message_stream_message_stream_post(
        self,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Streaming is not supported (capabilities.streaming=false) — return a typed UnsupportedOperation error (400)
        rather than a bare 404/405.

        Args:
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
            self._with_raw_response.message_stream_message_stream_post(
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def push_notification_config_tasks_task_id_push_notification_configs_config_id_get(
        self,
        task_id: str,
        config_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Push notifications are not supported (capabilities.pushNotifications=false).

        Args:
            task_id: Value sent with the request.
            config_id: Value sent with the request.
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
            self._with_raw_response.push_notification_config_tasks_task_id_push_notification_configs_config_id_get(
                task_id,
                config_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def push_notification_config_tasks_task_id_push_notification_configs_post(
        self,
        task_id: str,
        *,
        config_id: str | None = None,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Push notifications are not supported (capabilities.pushNotifications=false).

        Args:
            task_id: Value sent with the request.
            config_id: Value sent with the request.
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
            self._with_raw_response.push_notification_config_tasks_task_id_push_notification_configs_post(
                task_id,
                config_id=config_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    def send_message_message_send_post(
        self,
        body: SendMessageRequest | SendMessageRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a message to the AlgoVoi payment agent (A2A HTTP+JSON binding).

        Returns the completed Task as the bare resource, serialized to the negotiated A2A version (0.3 or 1.0). The
        AlgoVoi payment skills (verify-payment, create-checkout, check-status, post-twitter-checkout) are invoked via a
        ``skill`` marker in a DataPart; a skill-less message is acknowledged with a completed task.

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
            self._with_raw_response.send_message_message_send_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> A2AWithRawResponse:
        return self._with_raw_response


class AsyncA2A:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncA2AWithRawResponse(client, server)

    async def scoped_auth_receipts_profile_ext_scoped_authorization_receipts_v1_head(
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
            await self._with_raw_response.scoped_auth_receipts_profile_ext_scoped_authorization_receipts_v1_head(
                request_options=request_options
            ),
        )

    async def a2a_a2a_post(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Any:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.a2a_a2a_post(request_options=request_options))

    async def a2a_gibberlink_a2a_gibberlink_post(
        self, *, tenant_id: UUID | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``POST`` request.

        Args:
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.a2a_gibberlink_a2a_gibberlink_post(
                tenant_id=tenant_id, request_options=request_options
            ),
        )

    async def a2a_hint_a2a_get(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Any:
        """A GET probe gets a helpful pointer rather than a bare 405; the real transport is POST.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.a2a_hint_a2a_get(request_options=request_options))

    async def a2a_jsonrpc_a2a_jsonrpc_post(
        self,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """A2A JSON-RPC 2.0 endpoint (advertised as the JSONRPC interface).

        Args:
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
            await self._with_raw_response.a2a_jsonrpc_a2a_jsonrpc_post(
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def cancel_task_tasks_task_id_cancel_post(
        self,
        task_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Cancel a task. Since AlgoVoi tasks complete synchronously, only tasks in 'submitted' or 'working' state can
        be cancelled. Completed/failed tasks return TaskNotCancelable.

        Args:
            task_id: Value sent with the request.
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
            await self._with_raw_response.cancel_task_tasks_task_id_cancel_post(
                task_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def delete_tasks_by_task_id_push_notification_configs_by_config_id(
        self,
        task_id: str,
        config_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Push notifications are not supported (capabilities.pushNotifications=false).

        Args:
            task_id: Value sent with the request.
            config_id: Value sent with the request.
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
            await self._with_raw_response.delete_tasks_by_task_id_push_notification_configs_by_config_id(
                task_id,
                config_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def extended_agent_card_extended_agent_card_get(
        self,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Authenticated extended agent card. Returns the base card enriched with tenant-specific endpoint info.

        Args:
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
            await self._with_raw_response.extended_agent_card_extended_agent_card_get(
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def get_tasks_by_task_id_push_notification_configs(
        self,
        task_id: str,
        *,
        config_id: str | None = None,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Push notifications are not supported (capabilities.pushNotifications=false).

        Args:
            task_id: Value sent with the request.
            config_id: Value sent with the request.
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
            await self._with_raw_response.get_tasks_by_task_id_push_notification_configs(
                task_id,
                config_id=config_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def get_task_tasks_task_id_get(
        self,
        task_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Get the current state of a task by ID (serialized to the negotiated version).

        Args:
            task_id: Value sent with the request.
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
            await self._with_raw_response.get_task_tasks_task_id_get(
                task_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def head_ext_scoped_authorization_receipts_v1(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``HEAD`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.head_ext_scoped_authorization_receipts_v1(request_options=request_options)
        )

    async def list_tasks_tasks_get(
        self,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """List recent tasks for this session. Returns tasks from the in-process store (TTL 10 minutes), serialized to
        the negotiated A2A version.

        Args:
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
            await self._with_raw_response.list_tasks_tasks_get(
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def message_stream_message_stream_post(
        self,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Streaming is not supported (capabilities.streaming=false) — return a typed UnsupportedOperation error (400)
        rather than a bare 404/405.

        Args:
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
            await self._with_raw_response.message_stream_message_stream_post(
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def push_notification_config_tasks_task_id_push_notification_configs_config_id_get(
        self,
        task_id: str,
        config_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Push notifications are not supported (capabilities.pushNotifications=false).

        Args:
            task_id: Value sent with the request.
            config_id: Value sent with the request.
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
            await self._with_raw_response.push_notification_config_tasks_task_id_push_notification_configs_config_id_get(
                task_id,
                config_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def push_notification_config_tasks_task_id_push_notification_configs_post(
        self,
        task_id: str,
        *,
        config_id: str | None = None,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Push notifications are not supported (capabilities.pushNotifications=false).

        Args:
            task_id: Value sent with the request.
            config_id: Value sent with the request.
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
            await self._with_raw_response.push_notification_config_tasks_task_id_push_notification_configs_post(
                task_id,
                config_id=config_id,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    async def send_message_message_send_post(
        self,
        body: SendMessageRequest | SendMessageRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Send a message to the AlgoVoi payment agent (A2A HTTP+JSON binding).

        Returns the completed Task as the bare resource, serialized to the negotiated A2A version (0.3 or 1.0). The
        AlgoVoi payment skills (verify-payment, create-checkout, check-status, post-twitter-checkout) are invoked via a
        ``skill`` marker in a DataPart; a skill-less message is acknowledged with a completed task.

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
            await self._with_raw_response.send_message_message_send_post(
                body,
                tenant_id=tenant_id,
                x_tenant_id=x_tenant_id,
                authorization=authorization,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncA2AWithRawResponse:
        return self._with_raw_response


class A2AWithRawResponse(BaseRawResponse[RawClient, Server]):
    def scoped_auth_receipts_profile_ext_scoped_authorization_receipts_v1_head(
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
            url_template=self._server.default("/ext/scoped-authorization-receipts/v1"),
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def a2a_a2a_post(self, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/a2a"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def a2a_gibberlink_a2a_gibberlink_post(
        self, *, tenant_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, A2AGibberlinkA2AGibberlinkPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/a2a/gibberlink"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[Any],
            error_mapper=a2_a_gibberlink_a2_a_gibberlink_post_error_mapper,
            request_options=request_options,
        )

    def a2a_hint_a2a_get(self, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]:
        """A GET probe gets a helpful pointer rather than a bare 405; the real transport is POST.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/a2a"),
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def a2a_jsonrpc_a2a_jsonrpc_post(
        self,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, A2AJsonrpcA2AJsonrpcPostErrorBody]:
        """A2A JSON-RPC 2.0 endpoint (advertised as the JSONRPC interface).

        Args:
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/a2a/jsonrpc"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=json_decoder[Any],
            error_mapper=a2_a_jsonrpc_a2_a_jsonrpc_post_error_mapper,
            request_options=request_options,
        )

    def cancel_task_tasks_task_id_cancel_post(
        self,
        task_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, CancelTaskTasksTaskIdCancelPostErrorBody]:
        """Cancel a task. Since AlgoVoi tasks complete synchronously, only tasks in 'submitted' or 'working' state can
        be cancelled. Completed/failed tasks return TaskNotCancelable.

        Args:
            task_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tasks/{task_id}:cancel"),
            path_params=[param[str]("task_id", task_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=json_decoder[Any],
            error_mapper=cancel_task_tasks_task_id_cancel_post_error_mapper,
            request_options=request_options,
        )

    def delete_tasks_by_task_id_push_notification_configs_by_config_id(
        self,
        task_id: str,
        config_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, DeleteTasksByTaskIdPushNotificationConfigsByConfigIdErrorBody]:
        """Push notifications are not supported (capabilities.pushNotifications=false).

        Args:
            task_id: Value sent with the request.
            config_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tasks/{task_id}/pushNotificationConfigs/{config_id}"),
            path_params=[param[str]("task_id", task_id), param[str]("config_id", config_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=json_decoder[Any],
            error_mapper=delete_tasks_by_task_id_push_notification_configs_by_config_id_error_mapper,
            request_options=request_options,
        )

    def extended_agent_card_extended_agent_card_get(
        self,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, ExtendedAgentCardExtendedAgentCardGetErrorBody]:
        """Authenticated extended agent card. Returns the base card enriched with tenant-specific endpoint info.

        Args:
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/extendedAgentCard"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=json_decoder[Any],
            error_mapper=extended_agent_card_extended_agent_card_get_error_mapper,
            request_options=request_options,
        )

    def get_tasks_by_task_id_push_notification_configs(
        self,
        task_id: str,
        *,
        config_id: str | None = None,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, GetTasksByTaskIdPushNotificationConfigsErrorBody]:
        """Push notifications are not supported (capabilities.pushNotifications=false).

        Args:
            task_id: Value sent with the request.
            config_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tasks/{task_id}/pushNotificationConfigs"),
            path_params=[param[str]("task_id", task_id)],
            query_params=[param[str | None]("config_id", config_id), param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=json_decoder[Any],
            error_mapper=get_tasks_by_task_id_push_notification_configs_error_mapper,
            request_options=request_options,
        )

    def get_task_tasks_task_id_get(
        self,
        task_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, GetTaskTasksTaskIdGetErrorBody]:
        """Get the current state of a task by ID (serialized to the negotiated version).

        Args:
            task_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tasks/{task_id}"),
            path_params=[param[str]("task_id", task_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=json_decoder[Any],
            error_mapper=get_task_tasks_task_id_get_error_mapper,
            request_options=request_options,
        )

    def head_ext_scoped_authorization_receipts_v1(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Send a ``HEAD`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="HEAD",
            url_template=self._server.default("/ext/scoped-authorization-receipts/v1"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_tasks_tasks_get(
        self,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, ListTasksTasksGetErrorBody]:
        """List recent tasks for this session. Returns tasks from the in-process store (TTL 10 minutes), serialized to
        the negotiated A2A version.

        Args:
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tasks"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=json_decoder[Any],
            error_mapper=list_tasks_tasks_get_error_mapper,
            request_options=request_options,
        )

    def message_stream_message_stream_post(
        self,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, MessageStreamMessageStreamPostErrorBody]:
        """Streaming is not supported (capabilities.streaming=false) — return a typed UnsupportedOperation error (400)
        rather than a bare 404/405.

        Args:
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/message:stream"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=json_decoder[Any],
            error_mapper=message_stream_message_stream_post_error_mapper,
            request_options=request_options,
        )

    def push_notification_config_tasks_task_id_push_notification_configs_config_id_get(
        self,
        task_id: str,
        config_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, PushNotificationConfigTasksTaskIdPushNotificationConfigsConfigIdGetErrorBody]:
        """Push notifications are not supported (capabilities.pushNotifications=false).

        Args:
            task_id: Value sent with the request.
            config_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tasks/{task_id}/pushNotificationConfigs/{config_id}"),
            path_params=[param[str]("task_id", task_id), param[str]("config_id", config_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=json_decoder[Any],
            error_mapper=push_notification_config_tasks_task_id_push_notification_configs_config_id_get_error_mapper,
            request_options=request_options,
        )

    def push_notification_config_tasks_task_id_push_notification_configs_post(
        self,
        task_id: str,
        *,
        config_id: str | None = None,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, PushNotificationConfigTasksTaskIdPushNotificationConfigsPostErrorBody]:
        """Push notifications are not supported (capabilities.pushNotifications=false).

        Args:
            task_id: Value sent with the request.
            config_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tasks/{task_id}/pushNotificationConfigs"),
            path_params=[param[str]("task_id", task_id)],
            query_params=[param[str | None]("config_id", config_id), param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=json_decoder[Any],
            error_mapper=push_notification_config_tasks_task_id_push_notification_configs_post_error_mapper,
            request_options=request_options,
        )

    def send_message_message_send_post(
        self,
        body: SendMessageRequest | SendMessageRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, SendMessageMessageSendPostErrorBody]:
        """Send a message to the AlgoVoi payment agent (A2A HTTP+JSON binding).

        Returns the completed Task as the bare resource, serialized to the negotiated A2A version (0.3 or 1.0). The
        AlgoVoi payment skills (verify-payment, create-checkout, check-status, post-twitter-checkout) are invoked via a
        ``skill`` marker in a DataPart; a skill-less message is acknowledged with a completed task.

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
            url_template=self._server.default("/message:send"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[SendMessageRequest | SendMessageRequestDict](body),
            decoder=json_decoder[Any],
            error_mapper=send_message_message_send_post_error_mapper,
            request_options=request_options,
        )


class AsyncA2AWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def scoped_auth_receipts_profile_ext_scoped_authorization_receipts_v1_head(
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
            url_template=self._server.default("/ext/scoped-authorization-receipts/v1"),
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def a2a_a2a_post(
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
            url_template=self._server.default("/a2a"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def a2a_gibberlink_a2a_gibberlink_post(
        self, *, tenant_id: UUID | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, A2AGibberlinkA2AGibberlinkPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            tenant_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/a2a/gibberlink"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[Any],
            error_mapper=a2_a_gibberlink_a2_a_gibberlink_post_error_mapper,
            request_options=request_options,
        )

    async def a2a_hint_a2a_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """A GET probe gets a helpful pointer rather than a bare 405; the real transport is POST.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/a2a"),
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def a2a_jsonrpc_a2a_jsonrpc_post(
        self,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, A2AJsonrpcA2AJsonrpcPostErrorBody]:
        """A2A JSON-RPC 2.0 endpoint (advertised as the JSONRPC interface).

        Args:
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/a2a/jsonrpc"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_json_decoder[Any],
            error_mapper=a2_a_jsonrpc_a2_a_jsonrpc_post_error_mapper,
            request_options=request_options,
        )

    async def cancel_task_tasks_task_id_cancel_post(
        self,
        task_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, CancelTaskTasksTaskIdCancelPostErrorBody]:
        """Cancel a task. Since AlgoVoi tasks complete synchronously, only tasks in 'submitted' or 'working' state can
        be cancelled. Completed/failed tasks return TaskNotCancelable.

        Args:
            task_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tasks/{task_id}:cancel"),
            path_params=[param[str]("task_id", task_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_json_decoder[Any],
            error_mapper=cancel_task_tasks_task_id_cancel_post_error_mapper,
            request_options=request_options,
        )

    async def delete_tasks_by_task_id_push_notification_configs_by_config_id(
        self,
        task_id: str,
        config_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, DeleteTasksByTaskIdPushNotificationConfigsByConfigIdErrorBody]:
        """Push notifications are not supported (capabilities.pushNotifications=false).

        Args:
            task_id: Value sent with the request.
            config_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tasks/{task_id}/pushNotificationConfigs/{config_id}"),
            path_params=[param[str]("task_id", task_id), param[str]("config_id", config_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_json_decoder[Any],
            error_mapper=delete_tasks_by_task_id_push_notification_configs_by_config_id_error_mapper,
            request_options=request_options,
        )

    async def extended_agent_card_extended_agent_card_get(
        self,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, ExtendedAgentCardExtendedAgentCardGetErrorBody]:
        """Authenticated extended agent card. Returns the base card enriched with tenant-specific endpoint info.

        Args:
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/extendedAgentCard"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[Any],
            error_mapper=extended_agent_card_extended_agent_card_get_error_mapper,
            request_options=request_options,
        )

    async def get_tasks_by_task_id_push_notification_configs(
        self,
        task_id: str,
        *,
        config_id: str | None = None,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, GetTasksByTaskIdPushNotificationConfigsErrorBody]:
        """Push notifications are not supported (capabilities.pushNotifications=false).

        Args:
            task_id: Value sent with the request.
            config_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tasks/{task_id}/pushNotificationConfigs"),
            path_params=[param[str]("task_id", task_id)],
            query_params=[param[str | None]("config_id", config_id), param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[Any],
            error_mapper=get_tasks_by_task_id_push_notification_configs_error_mapper,
            request_options=request_options,
        )

    async def get_task_tasks_task_id_get(
        self,
        task_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, GetTaskTasksTaskIdGetErrorBody]:
        """Get the current state of a task by ID (serialized to the negotiated version).

        Args:
            task_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tasks/{task_id}"),
            path_params=[param[str]("task_id", task_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[Any],
            error_mapper=get_task_tasks_task_id_get_error_mapper,
            request_options=request_options,
        )

    async def head_ext_scoped_authorization_receipts_v1(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Send a ``HEAD`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="HEAD",
            url_template=self._server.default("/ext/scoped-authorization-receipts/v1"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_tasks_tasks_get(
        self,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, ListTasksTasksGetErrorBody]:
        """List recent tasks for this session. Returns tasks from the in-process store (TTL 10 minutes), serialized to
        the negotiated A2A version.

        Args:
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tasks"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[Any],
            error_mapper=list_tasks_tasks_get_error_mapper,
            request_options=request_options,
        )

    async def message_stream_message_stream_post(
        self,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, MessageStreamMessageStreamPostErrorBody]:
        """Streaming is not supported (capabilities.streaming=false) — return a typed UnsupportedOperation error (400)
        rather than a bare 404/405.

        Args:
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/message:stream"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_json_decoder[Any],
            error_mapper=message_stream_message_stream_post_error_mapper,
            request_options=request_options,
        )

    async def push_notification_config_tasks_task_id_push_notification_configs_config_id_get(
        self,
        task_id: str,
        config_id: str,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, PushNotificationConfigTasksTaskIdPushNotificationConfigsConfigIdGetErrorBody]:
        """Push notifications are not supported (capabilities.pushNotifications=false).

        Args:
            task_id: Value sent with the request.
            config_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tasks/{task_id}/pushNotificationConfigs/{config_id}"),
            path_params=[param[str]("task_id", task_id), param[str]("config_id", config_id)],
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[param[str | None]("x-tenant-id", x_tenant_id), param[str | None]("authorization", authorization)],
            decoder=async_json_decoder[Any],
            error_mapper=push_notification_config_tasks_task_id_push_notification_configs_config_id_get_error_mapper,
            request_options=request_options,
        )

    async def push_notification_config_tasks_task_id_push_notification_configs_post(
        self,
        task_id: str,
        *,
        config_id: str | None = None,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, PushNotificationConfigTasksTaskIdPushNotificationConfigsPostErrorBody]:
        """Push notifications are not supported (capabilities.pushNotifications=false).

        Args:
            task_id: Value sent with the request.
            config_id: Value sent with the request.
            tenant_id: Value sent with the request.
            x_tenant_id: Value sent with the request.
            authorization: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tasks/{task_id}/pushNotificationConfigs"),
            path_params=[param[str]("task_id", task_id)],
            query_params=[param[str | None]("config_id", config_id), param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_json_decoder[Any],
            error_mapper=push_notification_config_tasks_task_id_push_notification_configs_post_error_mapper,
            request_options=request_options,
        )

    async def send_message_message_send_post(
        self,
        body: SendMessageRequest | SendMessageRequestDict,
        *,
        tenant_id: UUID | None = None,
        x_tenant_id: str | None = None,
        authorization: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, SendMessageMessageSendPostErrorBody]:
        """Send a message to the AlgoVoi payment agent (A2A HTTP+JSON binding).

        Returns the completed Task as the bare resource, serialized to the negotiated A2A version (0.3 or 1.0). The
        AlgoVoi payment skills (verify-payment, create-checkout, check-status, post-twitter-checkout) are invoked via a
        ``skill`` marker in a DataPart; a skill-less message is acknowledged with a completed task.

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
            url_template=self._server.default("/message:send"),
            query_params=[param[UUID | None]("tenant_id", tenant_id)],
            headers=[
                param[str | None]("x-tenant-id", x_tenant_id),
                param[str | None]("authorization", authorization),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[SendMessageRequest | SendMessageRequestDict](body),
            decoder=async_json_decoder[Any],
            error_mapper=send_message_message_send_post_error_mapper,
            request_options=request_options,
        )
