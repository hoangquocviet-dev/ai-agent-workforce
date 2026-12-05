# Sliding Window Rate Limiter Auditor

Automated static analysis skill for validating high-throughput sliding window and token bucket rate limiters against concurrency race conditions.

## Quick Start
Run the workflow validation directly via Python 3:
```bash
python3 workflow.py
```

## Audited Rules
- **RL001**: Detects decoupled Redis `GET` and `INCR` calls without Lua scripts (`EVAL`) or pipeline blocks, ensuring protection against race conditions under concurrent spikes.
