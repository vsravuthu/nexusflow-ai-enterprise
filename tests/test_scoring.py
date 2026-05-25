from packages.nexusflow_core.domain import Lead, LeadTemperature, Urgency
from packages.nexusflow_core.scoring import predict_no_show_risk, score_lead


def test_hot_referral_lead_scores_high():
    lead = Lead("1", "referral", "clinic", 8000, Urgency.HIGH, 0, 8, True)
    scored = score_lead(lead)

    assert scored.score >= 75
    assert scored.temperature == LeadTemperature.HOT
    assert scored.no_show_risk < 0.35


def test_stale_low_engagement_lead_scores_lower():
    lead = Lead("2", "manual", "other", 300, Urgency.LOW, 10, 0, False)
    scored = score_lead(lead)

    assert scored.score < 50
    assert scored.temperature == LeadTemperature.COLD
    assert scored.no_show_risk >= 0.45


def test_no_show_risk_is_clamped():
    lead = Lead("3", "manual", "other", 0, Urgency.LOW, 100, 0, True)
    assert 0.02 <= predict_no_show_risk(lead) <= 0.95
