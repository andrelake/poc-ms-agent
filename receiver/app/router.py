from typing import Any, Dict
from app.enums import Domain
from app.services import finance, logistics, hr

DOMAIN_SERVICES = {
    Domain.FINANCE: finance.process,
    Domain.LOGISTICS: logistics.process,
    Domain.HR: hr.process,
}


def route(domain: Domain, data: Dict[str, Any]) -> Dict[str, Any]:
    service_fn = DOMAIN_SERVICES[domain]
    return service_fn(data)
