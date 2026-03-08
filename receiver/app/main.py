import logging
from fastapi import FastAPI, HTTPException
from app.models import ProcessRequest, ProcessResponse
from app.classifier import classify_domain
from app.router import route

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

app = FastAPI(
    title="AI Domain Router",
    description="Receives a JSON payload + prompt and routes to the correct domain service via LLM classification.",
    version="0.1.0",
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/process", response_model=ProcessResponse)
def process(request: ProcessRequest):
    try:
        domain = classify_domain(request.data, request.prompt)
        result = route(domain, request.data)
        return ProcessResponse(domain=domain, result=result)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
