from __future__ import annotations

import pandas as pd
import streamlit as st

from packages.nexusflow_core.analytics import summarize_pipeline
from packages.nexusflow_core.domain import Lead, Urgency
from packages.nexusflow_core.scoring import score_lead
from packages.nexusflow_core.workflow import evaluate_workflows

st.set_page_config(page_title="NexusFlow AI Executive Dashboard", layout="wide")

st.title("NexusFlow AI Enterprise")
st.caption("AI-powered customer operations analytics and workflow automation.")

demo_leads = [
    Lead("lead_1001", "google_ads", "immigration", 3500, Urgency.HIGH, 1, 5, True),
    Lead("lead_1002", "referral", "clinic", 7000, Urgency.HIGH, 0, 7, True),
    Lead("lead_1003", "facebook", "real_estate", 1200, Urgency.MEDIUM, 4, 2, False),
    Lead("lead_1004", "manual", "other", 500, Urgency.LOW, 8, 0, False),
    Lead("lead_1005", "website", "legal", 4200, Urgency.MEDIUM, 2, 3, True),
]

summary = summarize_pipeline(demo_leads)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Leads", summary["lead_count"])
c2.metric("Average Score", summary["average_score"])
c3.metric("Hot Leads", summary["hot_leads"])
c4.metric("Avg No-Show Risk", f'{summary["average_no_show_risk"]:.0%}')

rows = []
for lead in demo_leads:
    scored = score_lead(lead)
    rows.append(
        {
            "Lead ID": lead.lead_id,
            "Industry": lead.industry,
            "Source": lead.source,
            "Budget": lead.budget,
            "Score": scored.score,
            "Temperature": scored.temperature.value,
            "No-Show Risk": scored.no_show_risk,
            "Recommended Action": scored.recommended_action,
        }
    )

df = pd.DataFrame(rows)

st.subheader("Pipeline Scoring")
st.dataframe(df, use_container_width=True)

st.subheader("Workflow Decisions")
selected = st.selectbox("Select lead", [lead.lead_id for lead in demo_leads])
lead = next(item for item in demo_leads if item.lead_id == selected)
scored = score_lead(lead)
workflow_df = pd.DataFrame([decision.__dict__ for decision in evaluate_workflows(scored)])
st.dataframe(workflow_df, use_container_width=True)

st.subheader("Score Explanation")
for reason in scored.reasons:
    st.write(f"- {reason}")
