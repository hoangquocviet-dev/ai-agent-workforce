---
name: read-replica-lag-routing-auditor
description: Audits backend data access layers and connection pools for safe read-replica routing thresholds, stale read tolerances, and failover fallbacks.
agent: backend-architect
version: 1.0.0
---

# Read Replica Lag Routing Auditor

## Overview
The **Read Replica Lag Routing Auditor** analyzes source code and configuration files in high-throughput distributed systems to verify that database read-routing logic incorporates explicit replication lag bounds, staleness checks, and safe fallback mechanisms to the primary database when replication drift exceeds acceptable SLAs.

## Core Capabilities
- Scans repository source files and connection configuration mappings for replica routing annotations or pool configurations.
- Detects unsafe read-from-replica queries bypassing session-consistency or causal-read barriers.
- Validates presence of maximum allowable lag thresholds (e.g., `max_replica_lag_ms`) and fallback exception handling.
- Outputs machine-readable JSON reports detailing compliance, identified violations, and recommended remediation strategies.

## Usage Guideline
Execute `workflow.py` pointing to the root of the service source tree or configuration directory to audit read-replica routing compliance.
