import logging
from typing import Any, Dict

logger = logging.getLogger(__name__)


def process(data: Dict[str, Any]) -> Dict[str, Any]:
    logger.info("[HR] Processing payload: %s", data)
    return {
        "domain": "hr",
        "status": "processed",
        "mock_result": {
            "employee_id": "EMP-20260308-042",
            "onboarding_ticket": "HR-TICKET-9981",
            "department_assigned": "Engineering",
            "payroll_registered": True,
            "received_fields": list(data.keys()),
        },
    }
