from __future__ import annotations

from collections.abc import Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.a2_a import AsyncA2A
from .apis.agent_auth import AsyncAgentAuth
from .apis.algo_voi_audit_verifier import AsyncAlgoVoiAuditVerifier
from .apis.algo_voi_verifiable_comms_agent import AsyncAlgoVoiVerifiableCommsAgent
from .apis.ap2 import AsyncAp2
from .apis.atb_license import AsyncAtbLicense
from .apis.bazaar import AsyncBazaar
from .apis.checkout import AsyncCheckout
from .apis.compliance import AsyncCompliance
from .apis.customers import AsyncCustomers
from .apis.discovery import AsyncDiscovery
from .apis.health import AsyncHealth
from .apis.mandate import AsyncMandate
from .apis.mandate_portal import AsyncMandatePortal
from .apis.mesh_federation import AsyncMeshFederation
from .apis.meta import AsyncMeta
from .apis.mpp import AsyncMpp
from .apis.payable import AsyncPayable
from .apis.payable_a2_a import AsyncPayableA2A
from .apis.payable_identity import AsyncPayableIdentity
from .apis.payment_links import AsyncPaymentLinks
from .apis.payouts import AsyncPayouts
from .apis.profiles import AsyncProfiles
from .apis.public import AsyncPublic
from .apis.public_resource import AsyncPublicResource
from .apis.recurr import AsyncRecurr
from .apis.recurr_public import AsyncRecurrPublic
from .apis.recurring import AsyncRecurring
from .apis.recurring_contracts import AsyncRecurringContracts
from .apis.recurring_hosted_auth import AsyncRecurringHostedAuth
from .apis.resources import AsyncResources
from .apis.signup import AsyncSignup
from .apis.subscriptions import AsyncSubscriptions
from .apis.suite_store import AsyncSuiteStore
from .apis.verify import AsyncVerify
from .apis.well_known import AsyncWellKnown
from .apis.x402 import AsyncX402
from .apis.x402_protected import AsyncX402Protected
from .base_client import DEFAULT_TIMEOUT, BaseAlgovoiCoUkClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAlgovoiCoUkClient(BaseAlgovoiCoUkClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AlgovoiCoUkClient/1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )

    @cached_property
    def well_known(self) -> AsyncWellKnown:
        return AsyncWellKnown(self._raw_client, self._server)

    @cached_property
    def a2_a(self) -> AsyncA2A:
        return AsyncA2A(self._raw_client, self._server)

    @cached_property
    def algo_voi_audit_verifier(self) -> AsyncAlgoVoiAuditVerifier:
        return AsyncAlgoVoiAuditVerifier(self._raw_client, self._server)

    @cached_property
    def algo_voi_verifiable_comms_agent(self) -> AsyncAlgoVoiVerifiableCommsAgent:
        return AsyncAlgoVoiVerifiableCommsAgent(self._raw_client, self._server)

    @cached_property
    def ap2(self) -> AsyncAp2:
        return AsyncAp2(self._raw_client, self._server)

    @cached_property
    def checkout(self) -> AsyncCheckout:
        return AsyncCheckout(self._raw_client, self._server)

    @cached_property
    def compliance(self) -> AsyncCompliance:
        return AsyncCompliance(self._raw_client, self._server)

    @cached_property
    def customers(self) -> AsyncCustomers:
        return AsyncCustomers(self._raw_client, self._server)

    @cached_property
    def discovery(self) -> AsyncDiscovery:
        return AsyncDiscovery(self._raw_client, self._server)

    @cached_property
    def health(self) -> AsyncHealth:
        return AsyncHealth(self._raw_client, self._server)

    @cached_property
    def meta(self) -> AsyncMeta:
        return AsyncMeta(self._raw_client, self._server)

    @cached_property
    def payment_links(self) -> AsyncPaymentLinks:
        return AsyncPaymentLinks(self._raw_client, self._server)

    @cached_property
    def payouts(self) -> AsyncPayouts:
        return AsyncPayouts(self._raw_client, self._server)

    @cached_property
    def profiles(self) -> AsyncProfiles:
        return AsyncProfiles(self._raw_client, self._server)

    @cached_property
    def public(self) -> AsyncPublic:
        return AsyncPublic(self._raw_client, self._server)

    @cached_property
    def resources(self) -> AsyncResources:
        return AsyncResources(self._raw_client, self._server)

    @cached_property
    def signup(self) -> AsyncSignup:
        return AsyncSignup(self._raw_client, self._server)

    @cached_property
    def subscriptions(self) -> AsyncSubscriptions:
        return AsyncSubscriptions(self._raw_client, self._server)

    @cached_property
    def verify(self) -> AsyncVerify:
        return AsyncVerify(self._raw_client, self._server)

    @cached_property
    def x402(self) -> AsyncX402:
        return AsyncX402(self._raw_client, self._server)

    @cached_property
    def agent_auth(self) -> AsyncAgentAuth:
        return AsyncAgentAuth(self._raw_client, self._server)

    @cached_property
    def atb_license(self) -> AsyncAtbLicense:
        return AsyncAtbLicense(self._raw_client, self._server)

    @cached_property
    def bazaar(self) -> AsyncBazaar:
        return AsyncBazaar(self._raw_client, self._server)

    @cached_property
    def mandate(self) -> AsyncMandate:
        return AsyncMandate(self._raw_client, self._server)

    @cached_property
    def mandate_portal(self) -> AsyncMandatePortal:
        return AsyncMandatePortal(self._raw_client, self._server)

    @cached_property
    def mesh_federation(self) -> AsyncMeshFederation:
        return AsyncMeshFederation(self._raw_client, self._server)

    @cached_property
    def mpp(self) -> AsyncMpp:
        return AsyncMpp(self._raw_client, self._server)

    @cached_property
    def payable(self) -> AsyncPayable:
        return AsyncPayable(self._raw_client, self._server)

    @cached_property
    def payable_a2_a(self) -> AsyncPayableA2A:
        return AsyncPayableA2A(self._raw_client, self._server)

    @cached_property
    def payable_identity(self) -> AsyncPayableIdentity:
        return AsyncPayableIdentity(self._raw_client, self._server)

    @cached_property
    def public_resource(self) -> AsyncPublicResource:
        return AsyncPublicResource(self._raw_client, self._server)

    @cached_property
    def recurr(self) -> AsyncRecurr:
        return AsyncRecurr(self._raw_client, self._server)

    @cached_property
    def recurr_public(self) -> AsyncRecurrPublic:
        return AsyncRecurrPublic(self._raw_client, self._server)

    @cached_property
    def recurring(self) -> AsyncRecurring:
        return AsyncRecurring(self._raw_client, self._server)

    @cached_property
    def recurring_contracts(self) -> AsyncRecurringContracts:
        return AsyncRecurringContracts(self._raw_client, self._server)

    @cached_property
    def recurring_hosted_auth(self) -> AsyncRecurringHostedAuth:
        return AsyncRecurringHostedAuth(self._raw_client, self._server)

    @cached_property
    def suite_store(self) -> AsyncSuiteStore:
        return AsyncSuiteStore(self._raw_client, self._server)

    @cached_property
    def x402_protected(self) -> AsyncX402Protected:
        return AsyncX402Protected(self._raw_client, self._server)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAlgovoiCoUkClient
