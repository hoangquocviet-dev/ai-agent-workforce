# File Descriptor Leak Correlator

An autonomous engineering skill designed for the **Root-Cause Debugger** (`root-cause-debugger`) agent to diagnose resource exhaustion and file descriptor leaks in production environments.

## Quick Start

Execute the diagnostic workflow script:

```bash
python3 workflow.py
```

## Integration

This analyzer integrates with container metrics collection pipelines to ingest JSON snapshots of process file handle tables, flagging resource leakage before kernel panics or `EMFILE` errors crash production services.
