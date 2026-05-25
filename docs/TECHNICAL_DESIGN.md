# Technical Design

## Domain Entities

- Tenant
- User
- Lead
- Appointment
- Campaign
- Workflow
- Event
- Message
- AuditLog

## Key APIs

| Endpoint | Purpose |
|---|---|
| `GET /health` | Service health |
| `POST /v1/tenants/{tenant_id}/leads/score` | Score a lead |
| `POST /v1/tenants/{tenant_id}/workflows/evaluate` | Evaluate workflow triggers |
| `POST /v1/tenants/{tenant_id}/messages/generate` | Generate follow-up communication |
| `GET /v1/tenants/{tenant_id}/analytics/summary` | Pipeline analytics |

## Event Contract

```json
{
  "event_type": "workflow.hot_lead_fast_lane.triggered",
  "tenant_id": "tenant_demo",
  "entity_id": "lead_1001",
  "payload": {
    "action": "Create advisor task",
    "priority": "critical"
  },
  "correlation_id": "uuid",
  "occurred_at": "iso-timestamp"
}
```

## Reliability Design

- Idempotency key on write APIs
- Dead-letter queue for failed workflows
- Retry with exponential backoff
- Correlation IDs across service calls
- Health checks and readiness checks
- SLOs for API latency and workflow processing time

## Scalability Design

- Stateless API containers
- Queue-based workflow processing
- Read replicas for analytics
- Caching for dashboard summaries
- Bulk import via async jobs
- Partitioning by tenant ID for high-scale datasets
