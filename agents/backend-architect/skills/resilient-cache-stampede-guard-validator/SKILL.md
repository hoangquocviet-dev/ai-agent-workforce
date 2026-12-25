---
name: Resilient Cache Stampede Guard Validator
description: Validates backend caching layer source code for proper implementation of probabilistic early expiration (XFetch algorithm) and distributed mutex locks to prevent cache stampede failures.
agent: backend-architect
version: 1.0.0
---

# Resilient Cache Stampede Guard Validator

Analyzes application source code to ensure high-throughput caching layers incorporate robust safeguards against cache stampede (thundering herd) phenomena.

## Core Inspection Rules
1. **Probabilistic Expiration**: Detects if cache read implementations factor in computation delta time and random jitter (XFetch pattern) prior to cache expiration.
2. **Mutex Guarding**: Ensures cache misses trigger single-flight or distributed lock acquisition paths to serialize backend data store access.
