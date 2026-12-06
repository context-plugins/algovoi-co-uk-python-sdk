from __future__ import annotations

from collections.abc import Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.a2_a import A2A
from .apis.agent_auth import AgentAuth
from .apis.algo_voi_audit_verifier import AlgoVoiAuditVerifier
from .apis.algo_voi_verifiable_comms_agent import AlgoVoiVerifiableCommsAgent
from .apis.ap2 import Ap2
from .apis.atb_license import AtbLicense
from .apis.bazaar import Bazaar
from .apis.checkout import Checkout
from .apis.compliance import Compliance
from .apis.customers import Customers
from .apis.discovery import Discovery
from .apis.health import Health
from .apis.mandate import Mandate
from .apis.mandate_portal import MandatePortal
from .apis.mesh_federation import MeshFederation
from .apis.meta import Meta
from .apis.mpp import Mpp
from .apis.payable import Payable
from .apis.payable_a2_a import PayableA2A
from .apis.payable_identity import PayableIdentity
from .apis.payment_links import PaymentLinks
from .apis.payouts import Payouts
from .apis.profiles import Profiles
from .apis.public import Public
from .apis.public_resource import PublicResource
from .apis.recurr import Recurr
from .apis.recurr_public import RecurrPublic
from .apis.recurring import Recurring
from .apis.recurring_contracts import RecurringContracts
from .apis.recurring_hosted_auth import RecurringHostedAuth
from .apis.resources import Resources
from .apis.signup import Signup
from .apis.subscriptions import Subscriptions
from .apis.suite_store import SuiteStore
from .apis.verify import Verify
from .apis.well_known import WellKnown
from .apis.x402 import X402
from .apis.x402_protected import X402Protected
from .base_client import DEFAULT_TIMEOUT, BaseAlgovoiCoUkClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    param,
)
from .server.server_config import ServerConfigOrDict


class AlgovoiCoUkClient(BaseAlgovoiCoUkClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
    def well_known(self) -> WellKnown:
        return WellKnown(self._raw_client, self._server)

    @cached_property
    def a2_a(self) -> A2A:
        return A2A(self._raw_client, self._server)

    @cached_property
    def algo_voi_audit_verifier(self) -> AlgoVoiAuditVerifier:
        return AlgoVoiAuditVerifier(self._raw_client, self._server)

    @cached_property
    def algo_voi_verifiable_comms_agent(self) -> AlgoVoiVerifiableCommsAgent:
        return AlgoVoiVerifiableCommsAgent(self._raw_client, self._server)

    @cached_property
    def ap2(self) -> Ap2:
        return Ap2(self._raw_client, self._server)

    @cached_property
    def checkout(self) -> Checkout:
        return Checkout(self._raw_client, self._server)

    @cached_property
    def compliance(self) -> Compliance:
        return Compliance(self._raw_client, self._server)

    @cached_property
    def customers(self) -> Customers:
        return Customers(self._raw_client, self._server)

    @cached_property
    def discovery(self) -> Discovery:
        return Discovery(self._raw_client, self._server)

    @cached_property
    def health(self) -> Health:
        return Health(self._raw_client, self._server)

    @cached_property
    def meta(self) -> Meta:
        return Meta(self._raw_client, self._server)

    @cached_property
    def payment_links(self) -> PaymentLinks:
        return PaymentLinks(self._raw_client, self._server)

    @cached_property
    def payouts(self) -> Payouts:
        return Payouts(self._raw_client, self._server)

    @cached_property
    def profiles(self) -> Profiles:
        return Profiles(self._raw_client, self._server)

    @cached_property
    def public(self) -> Public:
        return Public(self._raw_client, self._server)

    @cached_property
    def resources(self) -> Resources:
        return Resources(self._raw_client, self._server)

    @cached_property
    def signup(self) -> Signup:
        return Signup(self._raw_client, self._server)

    @cached_property
    def subscriptions(self) -> Subscriptions:
        return Subscriptions(self._raw_client, self._server)

    @cached_property
    def verify(self) -> Verify:
        return Verify(self._raw_client, self._server)

    @cached_property
    def x402(self) -> X402:
        return X402(self._raw_client, self._server)

    @cached_property
    def agent_auth(self) -> AgentAuth:
        return AgentAuth(self._raw_client, self._server)

    @cached_property
    def atb_license(self) -> AtbLicense:
        return AtbLicense(self._raw_client, self._server)

    @cached_property
    def bazaar(self) -> Bazaar:
        return Bazaar(self._raw_client, self._server)

    @cached_property
    def mandate(self) -> Mandate:
        return Mandate(self._raw_client, self._server)

    @cached_property
    def mandate_portal(self) -> MandatePortal:
        return MandatePortal(self._raw_client, self._server)

    @cached_property
    def mesh_federation(self) -> MeshFederation:
        return MeshFederation(self._raw_client, self._server)

    @cached_property
    def mpp(self) -> Mpp:
        return Mpp(self._raw_client, self._server)

    @cached_property
    def payable(self) -> Payable:
        return Payable(self._raw_client, self._server)

    @cached_property
    def payable_a2_a(self) -> PayableA2A:
        return PayableA2A(self._raw_client, self._server)

    @cached_property
    def payable_identity(self) -> PayableIdentity:
        return PayableIdentity(self._raw_client, self._server)

    @cached_property
    def public_resource(self) -> PublicResource:
        return PublicResource(self._raw_client, self._server)

    @cached_property
    def recurr(self) -> Recurr:
        return Recurr(self._raw_client, self._server)

    @cached_property
    def recurr_public(self) -> RecurrPublic:
        return RecurrPublic(self._raw_client, self._server)

    @cached_property
    def recurring(self) -> Recurring:
        return Recurring(self._raw_client, self._server)

    @cached_property
    def recurring_contracts(self) -> RecurringContracts:
        return RecurringContracts(self._raw_client, self._server)

    @cached_property
    def recurring_hosted_auth(self) -> RecurringHostedAuth:
        return RecurringHostedAuth(self._raw_client, self._server)

    @cached_property
    def suite_store(self) -> SuiteStore:
        return SuiteStore(self._raw_client, self._server)

    @cached_property
    def x402_protected(self) -> X402Protected:
        return X402Protected(self._raw_client, self._server)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AlgovoiCoUkClient
