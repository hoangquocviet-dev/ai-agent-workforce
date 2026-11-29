import ast
import json
import sys
from dataclasses import dataclass, asdict
from typing import List

@dataclass
class DunderViolation:
    class_name: str
    method_name: str
    violation_type: str
    message: str
    line_number: int

class DunderAuditor(ast.NodeVisitor):
    def __init__(self):
        self.violations: List[DunderViolation] = []
        self.current_class = None
        self.has_eq = False
        self.has_hash = False

    def visit_ClassDef(self, node: ast.ClassDef):
        old_class = self.current_class
        self.current_class = node.name
        self.has_eq = False
        self.has_hash = False
        
        # First pass to check methods
        for body_item in node.body:
            if isinstance(body_item, ast.FunctionDef):
                if body_item.name == '__eq__':
                    self.has_eq = True
                elif body_item.name == '__hash__':
                    self.has_hash = True

        if self.has_eq and not self.has_hash:
            self.violations.append(DunderViolation(
                class_name=node.name,
                method_name='__eq__',
                violation_type='MISSING_HASH',
                message=f"Class '{node.name}' implements '__eq__' but lacks '__hash__', breaking hashing contracts.",
                line_number=node.lineno
            ))

        self.generic_visit(node)
        self.current_class = old_class

    def visit_FunctionDef(self, node: ast.FunctionDef):
        if node.name in ('__init__', '__del__'):
            for child in ast.walk(node):
                if isinstance(child, ast.Call):
                    func = child.func
                    func_name = ''
                    if isinstance(func, ast.Name):
                        func_name = func.id
                    elif isinstance(func, ast.Attribute):
                        func_name = func.attr
                    
                    if func_name in ('open', 'requests', 'urllib', 'connect', 'query'):
                        self.violations.append(DunderViolation(
                            class_name=self.current_class or 'Global',
                            method_name=node.name,
                            violation_type='BLOCKING_IO_IN_DUNDER',
                            message=f"Magic method '{node.name}' contains potentially blocking I/O or network call '{func_name}'.",
                            line_number=child.lineno
                        ))
        self.generic_visit(node)

def audit_source(source_code: str) -> str:
    tree = ast.parse(source_code)
    auditor = DunderAuditor()
    auditor.visit(tree)
    results = [asdict(v) for v in auditor.violations]
    return json.dumps({"violations_count": len(results), "violations": results}, indent=2)

if __name__ == '__main__':
    test_code_1 = '''
class SafeModel:
    def __init__(self, x):
        self.x = x
    def __eq__(self, other):
        return self.x == other.x
'''
    res1 = json.loads(audit_source(test_code_1))
    assert res1['violations_count'] == 1, "Should catch missing __hash__"
    
    test_code_2 = '''
class BadModel:
    def __init__(self, path):
        self.file = open(path, 'r')
'''
    res2 = json.loads(audit_source(test_code_2))
    assert res2['violations_count'] == 1, "Should catch blocking I/O in __init__"
    
    print(json.dumps({"status": "SUCCESS", "message": "All dunder AST validation assertions passed perfectly."},indent=2))
    sys.exit(0)
