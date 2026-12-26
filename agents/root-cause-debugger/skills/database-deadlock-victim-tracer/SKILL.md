---
name: database-deadlock-victim-tracer
description: Isolates database deadlock events from error logs, correlates aborted victim transactions with conflicting query patterns, and maps resource contention hot spots.
agent: root-cause-debugger
version: 1.0.0
---

# Database Deadlock Victim Tracer

## Overview
The `database-deadlock-victim-tracer` utility parses database engine logs and error streams to extract deadlock graphs, isolate victim transactions, and identify mutually blocking query signatures.

## Workflow Instructions
1. Feed raw database logs or JSON-structured transaction records into the analyzer.
2. The utility parses serialization failure markers, deadlock graphs, and transaction IDs.
3. It outputs a structured summary of victim counts, recurring resource hashes, and recommended index adjustments or lock ordering fixes.
