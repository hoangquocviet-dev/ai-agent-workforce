import ast
import json
import sys
from dataclasses import dataclass, asdict
from typing import List

@dataclass
class ISPViolation:
    class_name: str
    method_count: int
    threshold: int
    line_number: int
    methods: List[str]

class ISPAuditor(ast.NodeVisitor):
    def __init__(self, max_methods: int = 5):
        self.max_methods = max_methods
        self.violations: List[ISPViolation] = []

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        public_methods = []
        for body_item in node.body:
            if isinstance(body_item, ast.FunctionDef):
                if not body_item.name.startswith('_') or body_item.name in ('__init__', '__call__'):
                    public_methods.append(body_item.name)
            elif isinstance(body_item, ast.AsyncFunctionDef):
                if not body_item.name.startswith('_'):
                    public_methods.append(body_item.name)

        method_count = len(public_methods)
        if method_count > self.max_methods:
            self.violations.append(ISPViolation(
                class_name=node.name,
                method_count=method_count,
                threshold=self.max_methods,
                line_number=node.lineno,
                methods=public_methods
            ))
        self.generic_visit(node)

def audit_source_code(source_code: str, max_methods: int = 5) -> str:
    try:
        tree = ast.parse(source_code)
    except SyntaxError as e:
        return json.dumps({"error": f"Syntax error in source: {str(e)}"})

    auditor = ISPAuditor(max_methods=max_methods)
    auditor.visit(tree)
    result = {
        "total_violations": len(auditor.violations),
        "violations": [asdict(v) for v in auditor.violations]
    }
    return json.dumps(result, indent=2)

if __name__ == '__main__':
    sample_compliant = '''
class SmallInterface:
    def read(self):
        pass
    def write(self):
        pass
'''

    sample_violation = '''
class MonolithicService:
    def get_user(self): pass
    def save_user(self): pass
    def delete_user(self): pass
    def generate_report(self): pass
    def send_email(self): pass
    def audit_logs(self): pass
'''

    res1 = json.loads(audit_source_code(sample_compliant, max_methods=3))
    assert res1['total_violations'] == 0, "Compliant code failed"

    res2 = json.loads(audit_source_code(sample_violation, max_methods=3))
    assert res2['total_violations'] == 1, "Violation not detected"
    assert res2['violations'][0]['class_name'] == 'MonolithicService'
    assert res2['violations'][0]['method_count'] == 6

    print(json.dumps({
        "status": "success",
        "message": "Interface Segregation Method Count Auditor checks passed successfully.",
        "test_results": [res1, res2]
    }, indent=2))
    sys.exit(0)
