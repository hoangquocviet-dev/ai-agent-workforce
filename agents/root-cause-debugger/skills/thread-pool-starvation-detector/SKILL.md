---
name: thread-pool-starvation-detector
description: Isolate thread pool exhaustion and task queue latency bottlenecks from thread dump and metric telemetry payloads.
agent: root-cause-debugger
version: 1.0.0
---

# Thread Pool Starvation Detector

Isolates thread pool starvation patterns by parsing thread state distributions and pending task queue durations from diagnostic logs.

## Core Capabilities
- Analyzes thread state breakdowns (RUNNABLE, WAITING, BLOCKED).
- Calculates task queue wait time inflation metrics.
- Identifies resource exhaustion vectors.
