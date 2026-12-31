import os
import re
import json
import ast
from dataclasses import dataclass, asdict
from typing import List, Dict, Any

@dataclass
class AuditFinding:
    file_path: str
    line_number: int
    rule_id: str
    severity: str
    message: str

class ReplicaLagAuditor(ast.NodeVisitor):
    def __init__(self, file_path: str, content: str):
        self.file_path = file_path
        self.content = content
        self.findings: List[AuditFinding] = []
        self.tree = ast.parse(content)
        
    def run(self) -> List[AuditFinding]:
        self.visit(self.tree)
        self.check_regex_patterns()
        return self.findings
        
    def visit_Call(self, node: ast.Call):
        func_name = ""
        if isinstance(node.func, ast.Name):
            func_name = node.func.id
        elif isinstance(node.func, ast.Attribute):
            func_name = node.func.attr
            
        if "replica" in func_name.lower() or "readonly" in func_name.lower():
            has_lag_check = False
            for keyword in node.keywords:
                if keyword.arg in ("max_lag", "lag_tolerance_ms", "stale_ok", "fallback_primary"):
                    has_lag_check = True
            if not has_lag_check:
                self.findings.append(AuditFinding(
                    file_path=self.file_path,
                    line_number=node.lineno,
                    rule_id="RR001",
                    severity="HIGH",
                    message=f"Replica query invocation '{func_name}' lacks explicit lag tolerance or primary fallback parameters."
                ))
        self.generic_visit(node)

    def check_regex_patterns(self):
        lines = self.content.splitlines()
        for idx, line in enumerate(lines, 1):
            if re.search(r"db\.replica\s*\.\s*query", line, re.IGNORECASE):
                if not re.search(r"lag|timeout|fallback", line, re.IGNORECASE):
                    self.findings.append(AuditFinding(
                        file_path=self.file_path,
                        line_number=idx,
                        rule_id="RR002",
                        severity="HIGH",
                        message="Direct replica query string lacks inline replication lag mitigation guards."
                    ))

def audit_source(files: Dict[str, str]) -> Dict[str, Any]:
    all_findings = []
    for path, content in files.items():
        try:
            auditor = ReplicaLagAuditor(path, content)
            all_findings.extend(auditor.run())
        except SyntaxError as e:
            all_findings.append(AuditFinding(
                file_path=path,
                line_number=e.lineno or 1,
                rule_id="SYNTAX_ERROR",
                severity="ERROR",
                message=f"Failed to parse Python file: {e.msg}"
            ))
            
    return {
        "status": "FAIL" if any(f.severity in ("HIGH", "ERROR") for f in all_findings) else "PASS",
        "total_findings": len(all_findings),
        "findings": [asdict(f) for f in all_findings]
    }

if __name__ == '__main__':
    test_files = {
        "src/service.py": """
import db
def get_user(user_id):
    return db.replica.query_user(user_id)
        """,
        "src/repo.py": """
import db
def get_balance(account_id):
    return db.replica_query(account_id, max_lag=500, fallback_primary=True)
        """
    }
    result = audit_source(test_files)
    print(json.dumps(result, indent=2))
    assert result["status"] == "FAIL"
    assert result["total_findings"] >= 1
    print("SUCCESS: Read Replica Lag Routing Auditor test cases passed.")
