from __future__ import annotations

from packages.nexusflow_core.domain import Lead, Urgency
from packages.nexusflow_core.events import EventEnvelope, InMemoryEventBus
from packages.nexusflow_core.scoring import score_lead
from packages.nexusflow_core.workflow import evaluate_workflows


def run_once() -> None:
    bus = InMemoryEventBus()
    lead = Lead("lead_worker_demo", "referral", "clinic", 6500, Urgency.HIGH, 0, 4, True)
    scored = score_lead(lead)
    for decision in evaluate_workflows(scored):
        if decision.should_trigger:
            bus.publish(
                EventEnvelope(
                    event_type=f"workflow.{decision.workflow_name}.triggered",
                    tenant_id="tenant_demo",
                    entity_id=lead.lead_id,
                    payload={"action": decision.action, "priority": decision.priority},
                )
            )

    for event in bus.drain():
        print(event.to_dict())


if __name__ == "__main__":
    run_once()
