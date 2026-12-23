import ast
import json
import sys
import argparse
from dataclasses import dataclass, asdict
from typing import List

@dataclass
class Finding:
    file: str
    line: int
    sink: str
    severity: str
    message: str

class DeserializationVisitor(ast.NodeVisitor):
    def __init__(self, filename: str):
        self.filename = filename
        self.findings: List[Finding] = []
        self.imported_modules = set()

    def visit_Import(self, node: ast.Import):
        for alias in node.names:
            self.imported_modules.add(alias.name)
        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom):
        if node.module:
            for alias in node.names:
                self.imported_modules.add(f"{node.module}.{alias.name}")
        self.generic_visit(node)

    def visit_Call(self, node: ast.Call):
        sink_name = ""
        if isinstance(node.func, ast.Attribute):
            if isinstance(node.func.value, ast.Name):
                sink_name = f"{node.func.value.id}.{node.func.attr}"
        elif isinstance(node.func, ast.Name):
            sink_name = node.func.id

        if sink_name in (
            "pickle.load", "pickle.loads", "pickle.Unpickler",
            "cPickle.load", "cPickle.loads",
            "marshal.load", "marshal.loads",
            "shelve.open",
            "yaml.load"
        ):
            severity = "CRITICAL" if "pickle" in sink_name or "marshal" in sink_name else "HIGH"
            msg = f"Dangerous deserialization sink detected: {sink_name}"
            if sink_name == "yaml.load":
                # Check if Loader is specified and safe
                safe = False
                for kw in node.keywords:
                    if kw.arg == "Loader" and isinstance(kw.value, ast.Attribute) and kw.value.attr in ("SafeLoader", "BaseLoader"):
                        safe = True
                if safe:
                    severity = "LOW"
                    msg = "yaml.load used with safe loader."
                else:
                    msg = "yaml.load used without SafeLoader (potential arbitrary code execution)."
            
            self.findings.append(Finding(
                file=self.filename,
                line=node.lineno,
                sink=sink_name,
                severity=severity,
                message=msg
            ))

        self.generic_visit(node)

def audit_source_code(filename: str, source_code: str) -> List[Finding]:
    try:
        tree = ast.parse(source_code, filename=filename)
    except SyntaxError as e:
        return [Finding(file=filename, line=e.lineno or 0, sink="syntax_error", severity="INFO", message=str(e))]
    
    visitor = DeserializationVisitor(filename)
    visitor.visit(tree)
    return visitor.findings

if __name__ == "__main__":
    test_code_vulnerable = """
import pickle
import yaml

def load_data(raw):
    obj = pickle.loads(raw)
    config = yaml.load(raw)
    return obj
"""

    test_code_safe = """
import yaml
import json

def load_safe(raw):
    config = yaml.load(raw, Loader=yaml.SafeLoader)
    data = json.loads(raw)
    return data
"""

    findings_vuln = audit_source_code("vulnerable.py", test_code_vulnerable)
    findings_safe = audit_source_code("safe.py", test_code_safe)

    assert len(findings_vuln) == 2, f"Expected 2 findings, got {len(findings_vuln)}"
    assert findings_vuln[0].severity == "CRITICAL"
    assert findings_vuln[1].severity == "HIGH"

    assert len(findings_safe) == 1, f"Expected 1 finding for safe.py (low severity yaml.load)"
    assert findings_safe[0].severity == "LOW"

    summary = {
        "status": "success",
        "audited_files": 2,
        "total_findings": len(findings_vuln) + len(findings_safe),
        "findings": [asdict(f) for f in findings_vuln + findings_safe]
    }
    print(json.dumps(summary, indent=2))
    sys.exit(0)
