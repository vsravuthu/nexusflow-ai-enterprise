from __future__ import annotations

from dataclasses import asdict
from typing import Iterable

from packages.nexusflow_core.domain import Lead, LeadTemperature
from packages.nexusflow_core.scoring import score_lead


def summarize_pipeline(leads: Iterable[Lead]) -> dict:
    scored = [score_lead(lead) for lead in leads]
    if not scored:
        return {
            "lead_count": 0,
            "average_score": 0,
            "hot_leads": 0,
            "warm_leads": 0,
            "cold_leads": 0,
            "average_no_show_risk": 0,
            "top_recommendations": [],
        }

    return {
        "lead_count": len(scored),
        "average_score": round(sum(item.score for item in scored) / len(scored), 2),
        "hot_leads": sum(1 for item in scored if item.temperature == LeadTemperature.HOT),
        "warm_leads": sum(1 for item in scored if item.temperature == LeadTemperature.WARM),
        "cold_leads": sum(1 for item in scored if item.temperature == LeadTemperature.COLD),
        "average_no_show_risk": round(sum(item.no_show_risk for item in scored) / len(scored), 2),
        "top_recommendations": [asdict(item) for item in sorted(scored, key=lambda x: x.score, reverse=True)[:5]],
    }
