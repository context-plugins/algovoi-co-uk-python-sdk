from __future__ import annotations

from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_text_decoder,
    param,
    text_decoder,
    unwrap,
)
from ..errors.portal_page_recurr_portal_get_error import (
    PortalPageRecurrPortalGetErrorBody,
    portal_page_recurr_portal_get_error_mapper,
)
from ..errors.public_cancel_commit_recurr_cancel_cancel_secret_post_error import (
    PublicCancelCommitRecurrCancelCancelSecretPostErrorBody,
    public_cancel_commit_recurr_cancel_cancel_secret_post_error_mapper,
)
from ..errors.public_cancel_page_recurr_cancel_cancel_secret_get_error import (
    PublicCancelPageRecurrCancelCancelSecretGetErrorBody,
    public_cancel_page_recurr_cancel_cancel_secret_get_error_mapper,
)
from ..server.server import Server


class RecurrPublic:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = RecurrPublicWithRawResponse(client, server)

    def portal_page_recurr_portal_get(
        self, *, chain: str | None = "base_mainnet", request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Tenant-agnostic customer portal — connect wallet, see all subscriptions across every merchant who has billed
        that wallet.

        Embeds zero JS framework. Wallets:
        - EVM (Base, Tempo, ...): MetaMask injected provider + EIP-191 personal_sign
        - Solana: window.solana (Phantom)
        - Algorand / VOI: Pera, Defly, Lute (signData with "MX" prefix)
        - Stellar: Stellar Wallets Kit (Freighter, Albedo, xBull, Lobstr, Hana, Rabet)
        - Hedera: Hedera Wallet Connect (HashPack, Blade, Kabila) via Reown

        Security: pre-sale Comet third-pass review (2026-05-07, Task A) caught that the previous ``replace('"', "")``
        sanitisation of the ``chain`` query parameter was insufficient — single quotes and semicolons fell through into
        a JS string literal under the legacy 'unsafe-inline' CSP applied to /recurr/portal, enabling reflected XSS via
        ``?chain='; alert(1);//``. Replaced with a strict allowlist. The ``wc_pid`` reflection is also tightened to a
        32-char-hex regex even though it sources from settings.

        Args:
            chain: Default chain for wallet-connect
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.portal_page_recurr_portal_get(chain=chain, request_options=request_options)
        )

    def public_cancel_commit_recurr_cancel_cancel_secret_post(
        self, cancel_secret: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Send a ``POST`` request.

        Args:
            cancel_secret: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.public_cancel_commit_recurr_cancel_cancel_secret_post(
                cancel_secret, request_options=request_options
            ),
        )

    def public_cancel_page_recurr_cancel_cancel_secret_get(
        self, cancel_secret: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Send a ``GET`` request.

        Args:
            cancel_secret: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.public_cancel_page_recurr_cancel_cancel_secret_get(
                cancel_secret, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RecurrPublicWithRawResponse:
        return self._with_raw_response


class AsyncRecurrPublic:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncRecurrPublicWithRawResponse(client, server)

    async def portal_page_recurr_portal_get(
        self, *, chain: str | None = "base_mainnet", request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Tenant-agnostic customer portal — connect wallet, see all subscriptions across every merchant who has billed
        that wallet.

        Embeds zero JS framework. Wallets:
        - EVM (Base, Tempo, ...): MetaMask injected provider + EIP-191 personal_sign
        - Solana: window.solana (Phantom)
        - Algorand / VOI: Pera, Defly, Lute (signData with "MX" prefix)
        - Stellar: Stellar Wallets Kit (Freighter, Albedo, xBull, Lobstr, Hana, Rabet)
        - Hedera: Hedera Wallet Connect (HashPack, Blade, Kabila) via Reown

        Security: pre-sale Comet third-pass review (2026-05-07, Task A) caught that the previous ``replace('"', "")``
        sanitisation of the ``chain`` query parameter was insufficient — single quotes and semicolons fell through into
        a JS string literal under the legacy 'unsafe-inline' CSP applied to /recurr/portal, enabling reflected XSS via
        ``?chain='; alert(1);//``. Replaced with a strict allowlist. The ``wc_pid`` reflection is also tightened to a
        32-char-hex regex even though it sources from settings.

        Args:
            chain: Default chain for wallet-connect
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.portal_page_recurr_portal_get(chain=chain, request_options=request_options)
        )

    async def public_cancel_commit_recurr_cancel_cancel_secret_post(
        self, cancel_secret: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Send a ``POST`` request.

        Args:
            cancel_secret: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.public_cancel_commit_recurr_cancel_cancel_secret_post(
                cancel_secret, request_options=request_options
            ),
        )

    async def public_cancel_page_recurr_cancel_cancel_secret_get(
        self, cancel_secret: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Send a ``GET`` request.

        Args:
            cancel_secret: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.public_cancel_page_recurr_cancel_cancel_secret_get(
                cancel_secret, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRecurrPublicWithRawResponse:
        return self._with_raw_response


class RecurrPublicWithRawResponse(BaseRawResponse[RawClient, Server]):
    def portal_page_recurr_portal_get(
        self, *, chain: str | None = "base_mainnet", request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, PortalPageRecurrPortalGetErrorBody]:
        """Tenant-agnostic customer portal — connect wallet, see all subscriptions across every merchant who has billed
        that wallet.

        Embeds zero JS framework. Wallets:
        - EVM (Base, Tempo, ...): MetaMask injected provider + EIP-191 personal_sign
        - Solana: window.solana (Phantom)
        - Algorand / VOI: Pera, Defly, Lute (signData with "MX" prefix)
        - Stellar: Stellar Wallets Kit (Freighter, Albedo, xBull, Lobstr, Hana, Rabet)
        - Hedera: Hedera Wallet Connect (HashPack, Blade, Kabila) via Reown

        Security: pre-sale Comet third-pass review (2026-05-07, Task A) caught that the previous ``replace('"', "")``
        sanitisation of the ``chain`` query parameter was insufficient — single quotes and semicolons fell through into
        a JS string literal under the legacy 'unsafe-inline' CSP applied to /recurr/portal, enabling reflected XSS via
        ``?chain='; alert(1);//``. Replaced with a strict allowlist. The ``wc_pid`` reflection is also tightened to a
        32-char-hex regex even though it sources from settings.

        Args:
            chain: Default chain for wallet-connect
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/recurr/portal"),
            query_params=[param[str | None]("chain", chain)],
            decoder=text_decoder[str],
            error_mapper=portal_page_recurr_portal_get_error_mapper,
            request_options=request_options,
        )

    def public_cancel_commit_recurr_cancel_cancel_secret_post(
        self, cancel_secret: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, PublicCancelCommitRecurrCancelCancelSecretPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            cancel_secret: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/recurr/cancel/{cancel_secret}"),
            path_params=[param[str]("cancel_secret", cancel_secret)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=text_decoder[str],
            error_mapper=public_cancel_commit_recurr_cancel_cancel_secret_post_error_mapper,
            request_options=request_options,
        )

    def public_cancel_page_recurr_cancel_cancel_secret_get(
        self, cancel_secret: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, PublicCancelPageRecurrCancelCancelSecretGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            cancel_secret: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/recurr/cancel/{cancel_secret}"),
            path_params=[param[str]("cancel_secret", cancel_secret)],
            decoder=text_decoder[str],
            error_mapper=public_cancel_page_recurr_cancel_cancel_secret_get_error_mapper,
            request_options=request_options,
        )


class AsyncRecurrPublicWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def portal_page_recurr_portal_get(
        self, *, chain: str | None = "base_mainnet", request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, PortalPageRecurrPortalGetErrorBody]:
        """Tenant-agnostic customer portal — connect wallet, see all subscriptions across every merchant who has billed
        that wallet.

        Embeds zero JS framework. Wallets:
        - EVM (Base, Tempo, ...): MetaMask injected provider + EIP-191 personal_sign
        - Solana: window.solana (Phantom)
        - Algorand / VOI: Pera, Defly, Lute (signData with "MX" prefix)
        - Stellar: Stellar Wallets Kit (Freighter, Albedo, xBull, Lobstr, Hana, Rabet)
        - Hedera: Hedera Wallet Connect (HashPack, Blade, Kabila) via Reown

        Security: pre-sale Comet third-pass review (2026-05-07, Task A) caught that the previous ``replace('"', "")``
        sanitisation of the ``chain`` query parameter was insufficient — single quotes and semicolons fell through into
        a JS string literal under the legacy 'unsafe-inline' CSP applied to /recurr/portal, enabling reflected XSS via
        ``?chain='; alert(1);//``. Replaced with a strict allowlist. The ``wc_pid`` reflection is also tightened to a
        32-char-hex regex even though it sources from settings.

        Args:
            chain: Default chain for wallet-connect
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/recurr/portal"),
            query_params=[param[str | None]("chain", chain)],
            decoder=async_text_decoder[str],
            error_mapper=portal_page_recurr_portal_get_error_mapper,
            request_options=request_options,
        )

    async def public_cancel_commit_recurr_cancel_cancel_secret_post(
        self, cancel_secret: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, PublicCancelCommitRecurrCancelCancelSecretPostErrorBody]:
        """Send a ``POST`` request.

        Args:
            cancel_secret: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/recurr/cancel/{cancel_secret}"),
            path_params=[param[str]("cancel_secret", cancel_secret)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_text_decoder[str],
            error_mapper=public_cancel_commit_recurr_cancel_cancel_secret_post_error_mapper,
            request_options=request_options,
        )

    async def public_cancel_page_recurr_cancel_cancel_secret_get(
        self, cancel_secret: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, PublicCancelPageRecurrCancelCancelSecretGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            cancel_secret: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/recurr/cancel/{cancel_secret}"),
            path_params=[param[str]("cancel_secret", cancel_secret)],
            decoder=async_text_decoder[str],
            error_mapper=public_cancel_page_recurr_cancel_cancel_secret_get_error_mapper,
            request_options=request_options,
        )
