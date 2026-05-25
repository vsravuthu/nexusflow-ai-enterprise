# ADR 0002: Use Deterministic AI Fallback

## Status

Accepted

## Context

The platform should demonstrate AI-assisted communication, but the project must remain runnable without paid API keys.

## Decision

Implement deterministic AI-style message generation as a fallback. Later, add LLM provider abstraction with policy guardrails.

## Consequences

### Positive
- Testable
- Reliable
- No API key required
- Avoids hallucination in local demo

### Negative
- Less flexible than live LLM generation
