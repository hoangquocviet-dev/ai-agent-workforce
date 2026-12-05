---
name: sliding-window-rate-limiter-auditor
description: Audits backend Python implementations of rate limiters for race conditions, Redis multi-key atomicity bugs, and sliding window boundary accuracy under concurrent request spikes.
agent: backend-architect
version: 1.0.0
---

# Sliding Window Rate Limiter Auditor

## Overview
The `sliding-window-rate-limiter-auditor` skill statically inspects Python code implementing rate-limiting algorithms (Token Bucket, Leaky Bucket, Fixed Window, and Sliding Window Log/Counter) to verify transactional safety, atomic Redis script usage, and precision under distributed concurrency.

## Key Capabilities
- **Atomic Storage Validation**: Detects non-atomic read-modify-write patterns against Redis or caching layers lacking Lua scripting or MULTI/EXEC pipelines.
- **Window Boundary Verification**: Validates whether sliding window implementations correctly weigh previous window counts to prevent rate-limit evasion at boundary edges.
- **Concurrency Guard Inspection**: Flags missing thread or distributed locks around shared in-memory counters.

## Execution Workflow
1. Parses source files using AST.
2. Identifies rate limiter classes and caching calls.
3. Checks for race condition vectors (e.g., separate `GET` and `SET` operations without locks).
4. Outputs a structured JSON compliance audit with actionable remediation steps.
