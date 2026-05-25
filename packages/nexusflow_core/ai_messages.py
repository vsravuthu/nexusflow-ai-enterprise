from __future__ import annotations

from packages.nexusflow_core.domain import Lead, ScoredLead


def generate_follow_up_message(lead: Lead, scored_lead: ScoredLead, channel: str = "email") -> str:
    """Deterministic AI-style message generator.

    In a deployed system, this layer can call an LLM with guardrails.
    This fallback keeps the project runnable without external API keys.
    """
    greeting = "Hello"
    urgency_line = {
        "high": "Since your request looks time-sensitive, I wanted to follow up quickly.",
        "medium": "I wanted to follow up and help you move to the next step.",
        "low": "I wanted to share a quick follow-up in case this is still useful.",
    }.get(lead.urgency.value, "I wanted to follow up on your request.")

    if scored_lead.temperature.value == "hot":
        cta = "Would you like to confirm a time today so we can help you immediately?"
    elif scored_lead.temperature.value == "warm":
        cta = "Would tomorrow or the next business day work for a quick discussion?"
    else:
        cta = "Would you like me to send useful information and check back later?"

    if channel == "sms":
        return f"{greeting}, {urgency_line} {cta}"

    return (
        f"{greeting},\n\n"
        f"{urgency_line}\n\n"
        f"Based on your request, our team can help with the next steps and answer any questions. "
        f"{cta}\n\n"
        f"Thank you,\nNexusFlow AI Assistant"
    )
