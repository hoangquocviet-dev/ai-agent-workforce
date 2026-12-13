---
name: Asyncio Task Leak Detector
description: Detects leaked, unawaited, or orphaned asyncio background tasks in Python production applications by analyzing async stack traces and lifecycle event logs.
agent: root-cause-debugger
version: 1.0.0
---

# Asyncio Task Leak Detector

## Overview
Detects orphaned or leaked background tasks in Python `asyncio` runtimes. Orphaned tasks consume memory, hold references to closed database connections or open network sockets, and cause severe resource exhaustion.

## Capabilities
- Parses async event traces and task lifecycle logs.
- Identifies tasks stuck in `PENDING` states without cancellation handles.
- Correlates task creation call sites with memory growth metrics.

## Usage
Execute `workflow.py` to run structural assertions and inspect task diagnostics.
