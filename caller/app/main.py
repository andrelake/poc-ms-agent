import os
import time
import httpx
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

RECEIVER_URL = os.environ.get("RECEIVER_URL", "http://receiver:8000")

EXAMPLES = [
    {
        "description": "Should be classified as FINANCE",
        "payload": {
            "data": {
                "invoice_id": "INV-2026-0042",
                "amount": 15000.00,
                "currency": "USD",
                "due_date": "2026-03-15",
                "vendor": "Acme Corp",
                "payment_method": "wire_transfer",
            },
            "prompt": "Process this invoice payment and validate the transaction amount against our budget.",
        },
    },
    {
        "description": "Should be classified as LOGISTICS",
        "payload": {
            "data": {
                "order_id": "ORD-9981",
                "origin": "São Paulo, BR",
                "destination": "New York, US",
                "weight_kg": 12.5,
                "items": ["laptop", "keyboard", "monitor"],
                "priority": "express",
            },
            "prompt": "Schedule the shipment and assign a carrier for this international delivery order.",
        },
    },
    {
        "description": "Should be classified as HR",
        "payload": {
            "data": {
                "candidate_name": "Jane Doe",
                "position": "Senior Software Engineer",
                "department": "Engineering",
                "start_date": "2026-04-01",
                "salary": 120000,
                "contract_type": "full_time",
            },
            "prompt": "Register this new hire, create their employee profile, and initiate the onboarding process.",
        },
    },
]


def wait_for_receiver(max_retries: int = 10, delay: float = 2.0) -> None:
    for attempt in range(1, max_retries + 1):
        try:
            response = httpx.get(f"{RECEIVER_URL}/health", timeout=5)
            if response.status_code == 200:
                logger.info("Receiver is ready.")
                return
        except httpx.RequestError:
            pass
        logger.info("Waiting for receiver... attempt %d/%d", attempt, max_retries)
        time.sleep(delay)
    raise RuntimeError("Receiver did not become ready in time.")


def run() -> None:
    wait_for_receiver()

    for i, example in enumerate(EXAMPLES, start=1):
        logger.info("=" * 60)
        logger.info("Example %d: %s", i, example["description"])
        logger.info("Sending payload: %s", example["payload"])

        try:
            response = httpx.post(
                f"{RECEIVER_URL}/process",
                json=example["payload"],
                timeout=30,
            )
            response.raise_for_status()
            result = response.json()
            logger.info("Response: %s", result)
        except httpx.HTTPStatusError as exc:
            logger.error("HTTP error %s: %s", exc.response.status_code, exc.response.text)
        except Exception as exc:
            logger.error("Unexpected error: %s", exc)

        time.sleep(1)

    logger.info("=" * 60)
    logger.info("All examples sent.")


if __name__ == "__main__":
    run()
