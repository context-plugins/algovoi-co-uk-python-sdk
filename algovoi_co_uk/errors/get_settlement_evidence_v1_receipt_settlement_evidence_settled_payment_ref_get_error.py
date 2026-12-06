from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

GetSettlementEvidenceV1ReceiptSettlementEvidenceSettledPaymentRefGetErrorBody: TypeAlias = (
    HttpValidationError | RawError
)


@dataclass(frozen=True, slots=True)
class _GetSettlementEvidenceV1ReceiptSettlementEvidenceSettledPaymentRefGetError:
    def map(
        self, status_code: int, content: bytes
    ) -> GetSettlementEvidenceV1ReceiptSettlementEvidenceSettledPaymentRefGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


get_settlement_evidence_v1_receipt_settlement_evidence_settled_payment_ref_get_error_mapper: Final[
    ErrorMapper[GetSettlementEvidenceV1ReceiptSettlementEvidenceSettledPaymentRefGetErrorBody]
] = _GetSettlementEvidenceV1ReceiptSettlementEvidenceSettledPaymentRefGetError()
