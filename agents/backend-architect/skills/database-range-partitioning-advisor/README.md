# Database Range Partitioning Advisor

Automated static analyzer for database DDL schemas to ensure optimal range partitioning in distributed datastores.

## Features
- Detects single-column monotonic range partitioning risks.
- Recommends multi-column or hash-subpartitioning strategies.
- Zero external dependencies.

## Usage
Execute `python workflow.py` to validate sample schema definitions against high-throughput bottleneck patterns.
