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
    pattern: str
    description: str

class ReflectionAuditor(ast.NodeVisitor):
    def __init__(self, filename: str):
        self.filename = filename
        self.findings: List[Finding] = []

    def visit_Call(self, node: ast.Call):
        if isinstance(node.func, ast.Name):
            if node.func.id in ('setattr', 'getattr', 'eval', 'exec'):
                self.findings.append(Finding(
                    file=self.filename,
                    line=node.lineno,
                    pattern=node.func.id,
                    description=f"Unsafe dynamic execution or property access via built-in '{node.func.id}'."
                ))
        self.generic_visit(node)

    def visit_Attribute(self, node: ast.Attribute):
        if node.attr in ('__dict__', '__globals__', '__code__', '__subclasses__'):
            self.findings.append(Finding(
                file=self.filename,
                line=node.lineno,
                pattern=node.attr,
                description=f"Access to sensitive internal python attribute '{node.attr}' detected."
            ))
        self.generic_visit(node)

def audit_source(source_code: str, filename: str = "inline_test.py") -> List[dict]:
    try:
        tree = ast.parse(source_code, filename=filename)
    except SyntaxError as e:
        return [asdict(Finding(filename, e.lineno or 0, "SyntaxError", str(e)))]
    auditor = ReflectionAuditor(filename)
    auditor.visit(tree)
    return [asdict(f) for f in auditor.findings]

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--target', default=None)
    args = parser.parse_args()

    test_code_safe = """
x = obj.safe_attribute
print(x)
"""

    test_code_vuln = """
setattr(user_obj, request.form['field'], request.form['val'])
print(obj.__dict__)
exec(user_input)
"""

    res_safe = audit_source(test_code_safe, "safe.py")
    res_vuln = audit_source(test_code_vuln, "vuln.py")

    assert len(res_safe) == 0, "Safe code flagged incorrectly"
    assert len(res_vuln) == 3, f"Expected 3 findings, got {len(res_vuln)}"

    summary = {
        "status": "success",
        "findings_count": len(res_vuln),
        "findings": res_vuln
    }
    print(json.dumps(summary, indent=2))
    sys.exit(0)
