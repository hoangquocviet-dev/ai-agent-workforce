"""
Kubernetes Graceful Shutdown & Health Probe Validator
Audits K8s manifests for zero-downtime readiness, liveness, and termination configuration.
"""

import json
import re
import sys
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Any

@dataclass
class ValidationIssue:
    severity: str  # ERROR, WARNING
    message: str
    recommendation: str

@dataclass
class ValidationResult:
    valid: bool
    issues: List[Dict[str, Any]] = field(default_factory=list)

class K8sProbeValidator:
    def __init__(self, manifest_content: str):
        self.content = manifest_content

    def analyze(self) -> ValidationResult:
        issues = []
        
        # Simple structural checks via regex parsing for demonstration stability without PyYAML
        has_readiness = "readinessProbe" in self.content
        has_liveness = "livenessProbe" in self.content
        has_prestop = "preStop" in self.content
        
        grace_period_match = re.search(r'terminationGracePeriodSeconds:\s*(\d+)', self.content)
        grace_period = int(grace_period_match.group(1)) if grace_period_match else 30

        if not has_readiness:
            issues.append(asdict(ValidationIssue(
                severity="ERROR",
                message="ReadinessProbe is missing from container specification.",
                recommendation="Add a readinessProbe to prevent routing traffic to pods before they are ready to serve requests."
            )))

        if not has_liveness:
            issues.append(asdict(ValidationIssue(
                severity="WARNING",
                message="LivenessProbe is missing from container specification.",
                recommendation="Add a livenessProbe so Kubernetes can automatically restart dead or deadlocked containers."
            )))

        if grace_period < 15:
            issues.append(asdict(ValidationIssue(
                severity="ERROR",
                message=f"terminationGracePeriodSeconds is too low ({grace_period}s).",
                recommendation="Increase terminationGracePeriodSeconds to at least 30s to allow ongoing requests to complete and preStop hooks to finish."
            )))

        if has_readiness and not has_prestop and grace_period > 0:
            issues.append(asdict(ValidationIssue(
                severity="WARNING",
                message="PreStop hook is missing while graceful shutdown is enabled.",
                recommendation="Add a preStop hook with a 'sleep' command to allow endpoints to deregister from load balancers before SIGTERM arrives."
            )))

        valid = not any(i["severity"] == "ERROR" for i in issues)
        return ValidationResult(valid=valid, issues=issues)


def validate_manifest(yaml_text: str) -> Dict[str, Any]:
    validator = K8sProbeValidator(yaml_text)
    res = validator.analyze()
    return {
        "valid": res.valid,
        "issuesCount": len(res.issues),
        "issues": res.issues
    }

if __name__ == "__main__":
    # Unit Test Case 1: Well-configured deployment
    manifest_good = """
    apiVersion: apps/v1
    kind: Deployment
    spec:
      template:
        spec:
          terminationGracePeriodSeconds: 45
          containers:
          - name: app
            readinessProbe:
              httpGet:
                path: /healthz
                port: 8080
            livenessProbe:
              httpGet:
                path: /healthz
                port: 8080
            lifecycle:
              preStop:
                exec:
                  command: ["sh", "-c", "sleep 5"]
    """
    res1 = validate_manifest(manifest_good)
    assert res1["valid"] == True, "Test 1 failed: Expected valid configuration"

    # Unit Test Case 2: Poorly-configured deployment (missing probes & low grace period)
    manifest_bad = """
    apiVersion: apps/v1
    kind: Deployment
    spec:
      template:
        spec:
          terminationGracePeriodSeconds: 5
          containers:
          - name: app
    """
    res2 = validate_manifest(manifest_bad)
    assert res2["valid"] == False, "Test 2 failed: Expected invalid configuration"
    assert res2["issuesCount"] >= 2, "Test 2 failed: Expected multiple issues"

    print(json.dumps({
        "status": "SUCCESS",
        "testCasesPassed": 2,
        "summary": "All Kubernetes probe and shutdown validation checks completed successfully."
    }, indent=2))
    sys.exit(0)
