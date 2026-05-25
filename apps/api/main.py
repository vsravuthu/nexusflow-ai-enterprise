from __future__ import annotations

from dataclasses import asdict
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from packages.nexusflow_core.ai_messages import generate_follow_up_message
from packages.nexusflow_core.analytics import summarize_pipeline
from packages.nexusflow_core.domain import Lead, Urgency
from packages.nexusflow_core.scoring import score_lead
from packages.nexusflow_core.workflow import evaluate_workflows

app = FastAPI(
    title="NexusFlow AI Enterprise API",
    version="0.1.0",
    description="AI-powered business analytics and workflow automation platform.",
)


class LeadRequest(BaseModel):
    lead_id: str
    source: str = Field(examples=["google_ads", "referral", "website"])
    industry: str = Field(examples=["clinic", "immigration", "real_estate"])
    budget: float = Field(ge=0)
    urgency: Literal["low", "medium", "high"]
    days_since_contact: int = Field(ge=0)
    engagement_events: int = Field(ge=0)
    appointment_booked: bool


class MessageRequest(BaseModel):
    lead: LeadRequest
    channel: Literal["email", "sms"] = "email"


DEMO_LEADS = [
    Lead("lead_1001", "google_ads", "immigration", 3500, Urgency.HIGH, 1, 5, True),
    Lead("lead_1002", "referral", "clinic", 7000, Urgency.HIGH, 0, 7, True),
    Lead("lead_1003", "facebook", "real_estate", 1200, Urgency.MEDIUM, 4, 2, False),
    Lead("lead_1004", "manual", "other", 500, Urgency.LOW, 8, 0, False),
]


def to_domain(model: LeadRequest) -> Lead:
    return Lead(
        lead_id=model.lead_id,
        source=model.source,
        industry=model.industry,
        budget=model.budget,
        urgency=Urgency(model.urgency),
        days_since_contact=model.days_since_contact,
        engagement_events=model.engagement_events,
        appointment_booked=model.appointment_booked,
    )


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "nexusflow-api"}


@app.post("/v1/tenants/{tenant_id}/leads/score")
def lead_score(tenant_id: str, request: LeadRequest) -> dict:
    if not tenant_id:
        raise HTTPException(status_code=400, detail="tenant_id is required")
    scored = score_lead(to_domain(request))
    return asdict(scored)


@app.post("/v1/tenants/{tenant_id}/workflows/evaluate")
def workflow_evaluation(tenant_id: str, request: LeadRequest) -> dict:
    scored = score_lead(to_domain(request))
    decisions = evaluate_workflows(scored)
    return {
        "tenant_id": tenant_id,
        "lead": asdict(scored),
        "workflow_decisions": [asdict(item) for item in decisions],
    }


@app.post("/v1/tenants/{tenant_id}/messages/generate")
def message_generation(tenant_id: str, request: MessageRequest) -> dict:
    lead = to_domain(request.lead)
    scored = score_lead(lead)
    message = generate_follow_up_message(lead, scored, channel=request.channel)
    return {"tenant_id": tenant_id, "lead_id": lead.lead_id, "channel": request.channel, "message": message}


@app.get("/v1/tenants/{tenant_id}/analytics/summary")
def analytics_summary(tenant_id: str) -> dict:
    return {"tenant_id": tenant_id, "summary": summarize_pipeline(DEMO_LEADS)}
