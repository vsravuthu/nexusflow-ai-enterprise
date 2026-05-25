# Observability Plan

## Goals

- Trace API requests across workflow processing
- Track lead scoring latency
- Track workflow trigger volume
- Monitor error rates by endpoint
- Monitor no-show prevention workflow success
- Detect abnormal failure spikes

## Signals

### Logs
- Structured JSON logs
- Tenant ID
- Correlation ID
- User ID
- Event type
- Workflow name

### Metrics
- API request count
- API latency p95/p99
- Lead scoring latency
- Workflow decisions by type
- Queue depth
- Failed event count

### Traces
- API request span
- Scoring span
- Workflow evaluation span
- Message generation span
- Event publishing span

## Example SLOs

- 99% of lead scoring API requests complete under 500 ms
- 99.9% workflow event processing success rate
- Critical workflow processing delay under 2 minutes
