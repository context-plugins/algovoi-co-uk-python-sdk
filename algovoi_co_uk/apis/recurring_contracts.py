from __future__ import annotations

from typing import Any

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    async_json_decoder,
    json_decoder,
    raw_error_response,
    unwrap,
)
from ..server.server import Server


class RecurringContracts:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = RecurringContractsWithRawResponse(client, server)

    def get_algorand_spending_cap_vault_v1_v1_recurring_contracts_algorand_spending_cap_vault_v1_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Return the compiled approval + clear TEAL programs for the hosted-auth page to construct and sign the
        vault-deploy ApplicationCreate transaction.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_algorand_spending_cap_vault_v1_v1_recurring_contracts_algorand_spending_cap_vault_v1_get(
                request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RecurringContractsWithRawResponse:
        return self._with_raw_response


class AsyncRecurringContracts:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncRecurringContractsWithRawResponse(client, server)

    async def get_algorand_spending_cap_vault_v1_v1_recurring_contracts_algorand_spending_cap_vault_v1_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Return the compiled approval + clear TEAL programs for the hosted-auth page to construct and sign the
        vault-deploy ApplicationCreate transaction.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_algorand_spending_cap_vault_v1_v1_recurring_contracts_algorand_spending_cap_vault_v1_get(
                request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRecurringContractsWithRawResponse:
        return self._with_raw_response


class RecurringContractsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_algorand_spending_cap_vault_v1_v1_recurring_contracts_algorand_spending_cap_vault_v1_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Return the compiled approval + clear TEAL programs for the hosted-auth page to construct and sign the
        vault-deploy ApplicationCreate transaction.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/recurring/contracts/algorand/spending_cap_vault_v1"),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncRecurringContractsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_algorand_spending_cap_vault_v1_v1_recurring_contracts_algorand_spending_cap_vault_v1_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Return the compiled approval + clear TEAL programs for the hosted-auth page to construct and sign the
        vault-deploy ApplicationCreate transaction.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/recurring/contracts/algorand/spending_cap_vault_v1"),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
