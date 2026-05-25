# ADR 0001: Use Event-Driven Workflow Architecture

## Status

Accepted

## Context

The platform needs to support lead scoring, follow-up automation, no-show prevention, future CRM integrations, and notification workflows. These workflows should not block the main API response path.

## Decision

Use an event-driven architecture with a local in-memory event bus for MVP and a production mapping to SQS/EventBridge/Kafka.

## Consequences

### Positive
- Better scalability
- Better reliability
- Easier retries
- Clear workflow auditability

### Negative
- More moving parts
- Requires idempotency and event schema governance
