---
name: database-range-partitioning-advisor
description: Analyzes SQL schema definitions and access patterns to validate table range partitioning strategies, detect potential data skew hotspots, and recommend optimal partition keys for high-throughput distributed databases.
agent: backend-architect
version: 1.0.0
---

# Database Range Partitioning Advisor

## Overview
High-throughput distributed databases rely on effective range partitioning to distribute write load and storage evenly across shards. Poor partition key selection or monotonic keys (like auto-incrementing IDs or current timestamps) lead to severe write hotspots and lock contention.

This skill analyzes schema DDL definitions, primary keys, and sample query workloads using AST parsing to:
1. Detect monolithic or high-cardinality time-based partition keys prone to insertion bottlenecks.
2. Evaluate partition boundary intervals against expected ingestion volume.
3. Recommend compound or hashed range partition keys for evenly distributed throughput.

## Execution
Run the workflow validator using Python 3:
```bash
python workflow.py
```
