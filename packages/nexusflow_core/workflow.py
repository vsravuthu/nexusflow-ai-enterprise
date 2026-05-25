from __future__ import annotations

from packages.nexusflow_core.domain import LeadTemperature, ScoredLead, WorkflowDecision


def evaluate_workflows(scored_lead: ScoredLead) -> list[WorkflowDecision]:
    decisions: list[WorkflowDecision] = []

    decisions.append(
        WorkflowDecision(
            workflow_name="hot_lead_fast_lane",
            should_trigger=scored_lead.temperature == LeadTemperature.HOT,
            priority="critical" if scored_lead.temperature == LeadTemperature.HOT else "normal",
            action="Create high-priority advisor task and send immediate personalized message.",
            reason="Hot leads have the highest conversion and revenue potential.",
        )
    )

    decisions.append(
        WorkflowDecision(
            workflow_name="no_show_prevention",
            should_trigger=scored_lead.no_show_risk >= 0.45,
            priority="high" if scored_lead.no_show_risk >= 0.65 else "medium",
            action="Send reminder, request confirmation, and alert operations team.",
            reason=f"No-show risk is {scored_lead.no_show_risk:.0%}.",
        )
    )

    decisions.append(
        WorkflowDecision(
            workflow_name="warm_lead_nurture",
            should_trigger=scored_lead.temperature == LeadTemperature.WARM,
            priority="medium",
            action="Enroll in 3-step education and follow-up sequence.",
            reason="Warm leads need structured follow-up to convert.",
        )
    )

    decisions.append(
        WorkflowDecision(
            workflow_name="cold_lead_reactivation",
            should_trigger=scored_lead.temperature == LeadTemperature.COLD,
            priority="low",
            action="Enroll in low-frequency nurture campaign.",
            reason="Cold leads should not consume high-touch advisor time.",
        )
    )

    return decisions
