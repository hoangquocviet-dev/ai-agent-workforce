---
name: File Descriptor Leak Correlator
description: Detects system resource exhaustion and file descriptor leaks by parsing lsof snapshots, system logs, and process metrics to trace unclosed handles to specific code paths.
agent: root-cause-debugger
version: 1.0.0
---

# File Descriptor Leak Correlator

## Overview
The **File Descriptor Leak Correlator** skill analyzes operating system handle tables, `lsof` process outputs, and container runtime metrics to detect progressive file descriptor exhaustion. It isolates the exact socket connections, file handles, or pipe inodes leaking over time and correlates them with container execution lifetimes.

## Capabilities
- **Handle Growth Trend Analysis**: Evaluates time-series snapshots of open file descriptors per process ID (PID).
- **Resource Type Categorization**: Groups leaked handles into regular files, network sockets (`TCP`/`UDP`), anonymous pipes, and event polls (`epoll`/`inotify`).
- **Attribution & Root Cause**: Flags common leak patterns such as unclosed file handles in exception blocks or unmanaged connection pooling.

## Execution Workflow
1. Ingest input snapshot containing process descriptor counts and open file descriptor tables.
2. Filter out systemic shared library loads and standard streams (`stdin`, `stdout`, `stderr`).
3. Compute growth velocity and detect monotonic increases indicative of a leak.
4. Output structured remediation report and diagnostic data.
