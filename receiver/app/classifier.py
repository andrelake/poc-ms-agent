import os
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from app.enums import Domain

OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://host.docker.internal:11434")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "deepseek-r1:8b")


class DomainClassification(BaseModel):
    domain: Domain
    reasoning: str


def classify_domain(data: dict, prompt: str) -> Domain:
    llm = ChatOllama(
        model=OLLAMA_MODEL,
        base_url=OLLAMA_BASE_URL,
    )

    structured_llm = llm.with_structured_output(DomainClassification, method="json_mode")

    system_prompt = """You are a domain classifier. Given a JSON payload and a user prompt,
you must classify the request into exactly one of the following domains:
- finance: financial transactions, payments, invoices, budgets, costs, revenue
- logistics: shipping, delivery, inventory, warehouse, tracking, supply chain
- hr: employees, hiring, payroll, benefits, performance, onboarding

Analyze both the JSON data structure and the user prompt to determine the most appropriate domain.

You MUST respond with a valid JSON object and nothing else. No explanation outside the JSON.
The JSON must have exactly these two fields:
- "domain": one of "finance", "logistics", or "hr"
- "reasoning": a brief explanation of why you chose that domain

Example:
{{"domain": "finance", "reasoning": "The payload contains invoice and payment data."}}"""

    template = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "JSON payload: {data}\n\nUser prompt: {prompt}"),
    ])

    chain = template | structured_llm

    result: DomainClassification = chain.invoke({
        "data": str(data),
        "prompt": prompt,
    })

    return result.domain
