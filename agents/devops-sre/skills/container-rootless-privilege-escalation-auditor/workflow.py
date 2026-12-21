import json
import re
from dataclasses import dataclass
from typing import List, Dict, Any

@dataclass
class AuditResult:
    passed: bool
    violations: List[str]
    recommendations: List[str]

class ContainerSecurityAuditor:
    def __init__(self, dockerfile_content: str):
        self.lines = dockerfile_content.splitlines()

    def audit(self) -> AuditResult:
        violations = []
        recommendations = []
        has_user = False
        root_user = True

        for line in self.lines:
            cleaned = line.strip()
            if cleaned.upper().startswith('USER'):
                has_user = True
                parts = cleaned.split()
                if len(parts) > 1 and parts[1] not in ('0', 'root'):
                    root_user = False

            if 'CAP_SYS_ADMIN' in cleaned.upper() or 'CAP_NET_RAW' in cleaned.upper():
                violations.append(f"Dangerous capability detected in instruction: {cleaned}")

        if not has_user or root_user:
            violations.append("Container executes with root privileges (missing or root USER directive).")
            recommendations.append("Add a non-root user via 'RUN useradd -u 1000 appuser' and set 'USER appuser'.")

        if violations:
            recommendations.append("Drop all capabilities and selectively add only required ones.")

        return AuditResult(
            passed=len(violations) == 0,
            violations=violations,
            recommendations=recommendations
        )

if __name__ == '__main__':
    sample_insecure = "FROM python:3.11-slim\nRUN apt-get update && apt-get install -y curl\nCOPY . /app\nCMD [\"python\", \"/app/main.py\"]"
    auditor = ContainerSecurityAuditor(sample_insecure)
    res = auditor.audit()
    assert res.passed is False
    assert len(res.violations) > 0

    sample_secure = "FROM python:3.11-slim\nRUN useradd -u 1000 appuser\nUSER appuser\nCOPY . /app\nCMD [\"python\", \"/app/main.py\"]"
    auditor2 = ContainerSecurityAuditor(sample_secure)
    res2 = auditor2.audit()
    assert res2.passed is True

    summary = {
        "status": "success",
        "insecure_audit_passed": res.passed,
        "secure_audit_passed": res2.passed,
        "violations_found": len(res.violations)
    }
    print(json.dumps(summary))
