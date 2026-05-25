from __future__ import annotations

from packages.nexusflow_core.domain import Lead, LeadTemperature, ScoredLead, Urgency


SOURCE_WEIGHTS = {
    "referral": 18,
    "google_ads": 12,
    "website": 10,
    "linkedin": 8,
    "facebook": 6,
    "manual": 4,
}

INDUSTRY_COMPLEXITY = {
    "clinic": 8,
    "immigration": 10,
    "real_estate": 9,
    "legal": 9,
    "home_services": 6,
    "other": 4,
}


def clamp(value: float, min_value: float, max_value: float) -> float:
    return max(min_value, min(max_value, value))


def score_lead(lead: Lead) -> ScoredLead:
    """Rule-based scoring with explainability.

    The intent is not to pretend this is a fully trained production model.
    It is a transparent baseline that can be replaced by a trained ML model later.
    """
    score = 30
    reasons: list[str] = []

    source_points = SOURCE_WEIGHTS.get(lead.source, 3)
    score += source_points
    reasons.append(f"Source quality contributed {source_points} points.")

    industry_points = INDUSTRY_COMPLEXITY.get(lead.industry, INDUSTRY_COMPLEXITY["other"])
    score += industry_points
    reasons.append(f"Industry complexity contributed {industry_points} points.")

    if lead.budget >= 5000:
        score += 18
        reasons.append("High budget indicates strong commercial value.")
    elif lead.budget >= 2500:
        score += 10
        reasons.append("Medium budget indicates meaningful opportunity.")
    else:
        score += 3
        reasons.append("Lower budget reduced opportunity priority.")

    if lead.urgency == Urgency.HIGH:
        score += 15
        reasons.append("High urgency increased conversion likelihood.")
    elif lead.urgency == Urgency.MEDIUM:
        score += 8
        reasons.append("Medium urgency added moderate priority.")
    else:
        reasons.append("Low urgency limited immediate priority.")

    if lead.days_since_contact <= 1:
        score += 12
        reasons.append("Recent contact increases response probability.")
    elif lead.days_since_contact <= 3:
        score += 6
        reasons.append("Lead is still relatively fresh.")
    else:
        score -= min(20, lead.days_since_contact * 2)
        reasons.append("Lead is getting stale and needs reactivation.")

    engagement_points = min(15, lead.engagement_events * 3)
    score += engagement_points
    reasons.append(f"Engagement contributed {engagement_points} points.")

    if lead.appointment_booked:
        score += 10
        reasons.append("Booked appointment increases pipeline confidence.")

    score = int(clamp(score, 0, 100))

    if score >= 75:
        temperature = LeadTemperature.HOT
        action = "Assign to senior advisor and send immediate personalized follow-up."
    elif score >= 50:
        temperature = LeadTemperature.WARM
        action = "Send guided follow-up and schedule next contact within 24 hours."
    else:
        temperature = LeadTemperature.COLD
        action = "Add to nurture campaign and monitor engagement."

    no_show_risk = predict_no_show_risk(lead)

    return ScoredLead(
        lead_id=lead.lead_id,
        score=score,
        temperature=temperature,
        no_show_risk=no_show_risk,
        recommended_action=action,
        reasons=reasons,
    )


def predict_no_show_risk(lead: Lead) -> float:
    risk = 0.18

    if lead.appointment_booked:
        risk += 0.08

    if lead.days_since_contact > 3:
        risk += 0.18

    if lead.engagement_events <= 1:
        risk += 0.15

    if lead.urgency == Urgency.LOW:
        risk += 0.12
    elif lead.urgency == Urgency.HIGH:
        risk -= 0.06

    if lead.source in {"referral", "linkedin"}:
        risk -= 0.05

    if lead.budget < 1000:
        risk += 0.08

    return round(clamp(risk, 0.02, 0.95), 2)
