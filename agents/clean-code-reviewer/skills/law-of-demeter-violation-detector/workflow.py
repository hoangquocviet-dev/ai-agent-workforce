import ast
import json
import sys
from dataclasses import dataclass, asdict
from typing import List

@dataclass
class Violation:
    line: int
    expression: str
    depth: int
    message: str

class DemeterVisitor(ast.NodeVisitor):
    def __init__(self, max_depth: int = 2):
        self.max_depth = max_depth
        self.violations: List[Violation] = []

    def _get_chain_depth_and_str(self, node):
        depth = 0
        parts = []
        curr = node
        
        while isinstance(curr, (ast.Attribute, ast.Call)):
            if isinstance(curr, ast.Call):
                curr = curr.func
            if isinstance(curr, ast.Attribute):
                parts.append(curr.attr)
                depth += 1
                curr = curr.value
            else:
                break
                
        if isinstance(curr, ast.Name):
            parts.append(curr.id)
            
        parts.reverse()
        return depth, ".".join(parts)

    def visit_Expr(self, node: ast.Expr):
        self._check_node(node.value)
        self.generic_visit(node)

    def visit_Assign(self, node: ast.Assign):
        self._check_node(node.value)
        self.generic_visit(node)

    def _check_node(self, node):
        if isinstance(node, (ast.Attribute, ast.Call)):
            depth, expr_str = self._get_chain_depth_and_str(node)
            if depth > self.max_depth:
                self.violations.append(Violation(
                    line=node.lineno,
                    expression=expr_str,
                    depth=depth,
                    message=f"Law of Demeter violation: chain depth {depth} exceeds maximum allowed {self.max_depth}."
                ))

def analyze_code(source_code: str, max_depth: int = 2) -> List[dict]:
    tree = ast.parse(source_code)
    visitor = DemeterVisitor(max_depth=max_depth)
    visitor.visit(tree)
    return [asdict(v) for v in visitor.violations]

if __name__ == '__main__':
    code_clean = """
class Service:
    def run(self):
        self.manager.execute()
"""

    code_violation = """
class Service:
    def run(self):
        self.context.get_session().get_user().get_name()
"""

    res_clean = analyze_code(code_clean, max_depth=2)
    assert len(res_clean) == 0, "Clean code should have zero violations"

    res_violation = analyze_code(code_violation, max_depth=2)
    assert len(res_violation) == 1, "Violating code must be detected"
    assert res_violation[0]['depth'] == 4, "Depth should be correctly evaluated"

    output = {
        "status": "success",
        "clean_violations": len(res_clean),
        "detected_violations": res_violation
    }
    print(json.dumps(output, indent=2))
    sys.exit(0)
