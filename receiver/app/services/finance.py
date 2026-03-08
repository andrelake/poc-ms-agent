import logging
from typing import Any, Dict

logger = logging.getLogger(__name__)


def process(data: Dict[str, Any]) -> Dict[str, Any]:
    logger.info("[FINANCE] Processing payload: %s", data)
    return {
        "domain": "finance",
        "status": "processed",
        "mock_result": {
            "transaction_id": "TXN-20260308-001",
            "amount_validated": True,
            "currency": "USD",
            "ledger_entry": "recorded",
            "received_fields": list(data.keys()),
        },
    }
