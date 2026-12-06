import json
import re
import statistics
from dataclasses import dataclass
from typing import List, Dict, Any

@dataclass
class FileDescriptorRecord:
    pid: int
    process_name: str
    timestamp: str
    fd_count: int
    open_files: List[str]

class FileDescriptorLeakCorrelator:
    def __init__(self, warning_threshold: int = 500, growth_rate_threshold: float = 1.2):
        self.warning_threshold = warning_threshold
        self.growth_rate_threshold = growth_rate_threshold

    def parse_snapshot(self, raw_data: str) -> List[FileDescriptorRecord]:
        try:
            payload = json.loads(raw_data)
            records = []
            for item in payload.get("snapshots", []):
                records.append(FileDescriptorRecord(
                    pid=int(item["pid"]),
                    process_name=item["process_name"],
                    timestamp=item["timestamp"],
                    fd_count=int(item["fd_count"]),
                    open_files=item.get("open_files", [])
                ))
            return records
        except Exception as e:
            raise ValueError(f"Failed to parse diagnostic payload: {e}")

    def analyze_leaks(self, records: List[FileDescriptorRecord]) -> Dict[str, Any]:
        if not records:
            return {"status": "no_data", "leaks_detected": False}

        pid_groups: Dict[int, List[FileDescriptorRecord]] = {}
        for rec in records:
            pid_groups.setdefault(rec.pid, []).append(rec)

        leak_findings = []

        for pid, history in pid_groups.items():
            history.sort(key=lambda x: x.timestamp)
            counts = [h.fd_count for h in history]
            
            if len(counts) >= 2:
                initial = counts[0]
                final = counts[-1]
                growth_ratio = final / initial if initial > 0 else float(final)
            else:
                growth_ratio = 1.0

            max_fd = max(counts) if counts else 0
            latest_files = history[-1].open_files if history else []
            
            file_types = {"sockets": 0, "regular_files": 0, "pipes": 0, "other": 0}
            for f in latest_files:
                if "socket:" in f or "TCP" in f or "UDP" in f:
                    file_types["sockets"] += 1
                elif "pipe:" in f:
                    file_types["pipes"] += 1
                elif f.startswith("/"):
                    file_types["regular_files"] += 1
                else:
                    file_types["other"] += 1

            is_leaking = max_fd > self.warning_threshold and growth_ratio >= self.growth_rate_threshold

            if is_leaking:
                leak_findings.append({
                    "pid": pid,
                    "process_name": history[-1].process_name,
                    "max_fd_observed": max_fd,
                    "growth_ratio": round(growth_ratio, 2),
                    "file_breakdown": file_types,
                    "status": "CRITICAL_LEAK"
                })
            else:
                leak_findings.append({
                    "pid": pid,
                    "process_name": history[-1].process_name,
                    "max_fd_observed": max_fd,
                    "growth_ratio": round(growth_ratio, 2),
                    "file_breakdown": file_types,
                    "status": "STABLE"
                })

        return {
            "analyzed_pids": len(pid_groups),
            "leaks_detected": any(f["status"] == "CRITICAL_LEAK" for f in leak_findings),
            "findings": leak_findings
        }

if __name__ == '__main__':
    sample_payload = json.dumps({
        "snapshots": [
            {"pid": 1042, "process_name": "api-worker", "timestamp": "2023-10-25T10:00:00Z", "fd_count": 150, "open_files": ["/app/logs/server.log", "socket:[12345]"]},
            {"pid": 1042, "process_name": "api-worker", "timestamp": "2023-10-25T11:00:00Z", "fd_count": 650, "open_files": ["/app/logs/server.log", "socket:[12345]", "socket:[12346]", "socket:[12347]"]},
            {"pid": 2050, "process_name": "background-job", "timestamp": "2023-10-25T10:00:00Z", "fd_count": 45, "open_files": ["/tmp/data.csv"]}
        ]
    })

    correlator = FileDescriptorLeakCorrelator(warning_threshold=500, growth_rate_threshold=1.5)
    records = correlator.parse_snapshot(sample_payload)
    result = correlator.analyze_leaks(records)

    assert result["leaks_detected"] == True
    assert result["analyzed_pids"] == 2
    
    worker_finding = next(f for f in result["findings"] if f["pid"] == 1042)
    assert worker_finding["status"] == "CRITICAL_LEAK"
    assert worker_finding["file_breakdown"]["sockets"] == 3

    print(json.dumps({
        "skill": "file-descriptor-leak-correlator",
        "status": "success",
        "validation": "unit_tests_passed",
        "result": result
    }, indent=2))
