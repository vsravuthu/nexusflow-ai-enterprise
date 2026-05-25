from packages.nexusflow_core.domain import Lead, Urgency
from packages.nexusflow_core.scoring import score_lead
from packages.nexusflow_core.workflow import evaluate_workflows


def test_hot_lead_triggers_fast_lane():
    lead = Lead("1", "referral", "clinic", 9000, Urgency.HIGH, 0, 9, True)
    decisions = evaluate_workflows(score_lead(lead))

    fast_lane = next(item for item in decisions if item.workflow_name == "hot_lead_fast_lane")
    assert fast_lane.should_trigger is True
    assert fast_lane.priority == "critical"


def test_low_quality_lead_triggers_cold_nurture():
    lead = Lead("2", "manual", "other", 100, Urgency.LOW, 12, 0, False)
    decisions = evaluate_workflows(score_lead(lead))

    cold = next(item for item in decisions if item.workflow_name == "cold_lead_reactivation")
    assert cold.should_trigger is True
