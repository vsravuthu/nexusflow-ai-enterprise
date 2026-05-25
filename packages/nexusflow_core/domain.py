from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List


class Urgency(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class LeadTemperature(str, Enum):
    COLD = "cold"
    WARM = "warm"
    HOT = "hot"


@dataclass(frozen=True)
class Lead:
    lead_id: str
    source: str
    industry: str
    budget: float
    urgency: Urgency
    days_since_contact: int
    engagement_events: int
    appointment_booked: bool
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class ScoredLead:
    lead_id: str
    score: int
    temperature: LeadTemperature
    no_show_risk: float
    recommended_action: str
    reasons: List[str]


@dataclass(frozen=True)
class WorkflowDecision:
    workflow_name: str
    should_trigger: bool
    priority: str
    action: str
    reason: str
