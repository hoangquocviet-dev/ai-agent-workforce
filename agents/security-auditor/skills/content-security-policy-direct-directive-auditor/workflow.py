import ast
import json
import re
from dataclasses import dataclass
from typing import Dict, List, Any

@dataclass
class CSPFinding:
    directive: str
    issue: str
    severity: str

class CSPDirectiveAuditor:
    def __init__(self, policy_str: str):
        self.policy_str = policy_str
        self.findings: List[CSPFinding] = []

    def audit(self) -> List[Dict[str, str]]:
        try:
            clauses = [c.strip() for c in self.policy_str.split(';') if c.strip()]
            directives_found = set()
            for clause in clauses:
                parts = clause.split()
                if not parts:
                    continue
                dir_name = parts[0].lower()
                directives_found.add(dir_name)
                sources = parts[1:]
                
                if any('*' in s for s in sources):
                    self.findings.append(CSPFinding(dir_name, "Wildcard source '*' detected", "HIGH"))
                if any('unsafe-inline' in s for s in sources):
                    self.findings.append(CSPFinding(dir_name, "'unsafe-inline' weakens XSS protection", "MEDIUM"))
                if any('unsafe-eval' in s for s in sources):
                    self.findings.append(CSPFinding(dir_name, "'unsafe-eval' allows arbitrary code execution", "HIGH"))
            
            if 'default-src' not in directives_found:
                self.findings.append(CSPFinding("default-src", "Missing mandatory 'default-src' fallback directive", "HIGH"))
            if 'object-src' not in directives_found:
                self.findings.append(CSPFinding("object-src", "Missing secure 'object-src 'none'' restriction", "LOW"))
        except Exception as e:
            self.findings.append(CSPFinding("parser", str(e), "HIGH"))
        
        return [{'directive': f.directive, 'issue': f.issue, 'severity': f.severity} for f in self.findings]

if __name__ == '__main__':
    test_csp_1 = "default-src 'self'; script-src * 'unsafe-inline'; object-src 'none'"
    auditor_1 = CSPDirectiveAuditor(test_csp_1)
    res_1 = auditor_1.audit()
    assert len(res_1) >= 2, "Should catch wildcard and unsafe-inline"

    test_csp_2 = "default-src 'self'"
    auditor_2 = CSPDirectiveAuditor(test_csp_2)
    res_2 = auditor_2.audit()
    assert any(f['issue'].startswith("Missing secure 'object-src") for f in res_2), "Should flag missing object-src"

    summary = {
        "status": "success",
        "audited_policies": 2,
        "total_findings_test1": len(res_1),
        "total_findings_test2": len(res_2)
    }
    print(json.dumps(summary))
