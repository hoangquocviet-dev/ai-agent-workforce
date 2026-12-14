import ast
import json

class ComplexityVisitor(ast.NodeVisitor):
    def __init__(self):
        self.current_depth = 0
        self.max_depth = 0
        self.violations = []

    def visit_FunctionDef(self, node):
        old_depth = self.current_depth
        old_violations = len(self.violations)
        self.current_depth = 0
        self.generic_visit(node)
        if self.max_depth > 3:
            self.violations.append({
                "function": node.name,
                "max_nesting": self.max_depth,
                "lineno": node.lineno
            })
        self.current_depth = old_depth
        self.max_depth = 0

    def visit_If(self, node):
        self.current_depth += 1
        if self.current_depth > self.max_depth:
            self.max_depth = self.current_depth
        self.generic_visit(node)
        self.current_depth -= 1

    def visit_For(self, node):
        self.current_depth += 1
        if self.current_depth > self.max_depth:
            self.max_depth = self.current_depth
        self.generic_visit(node)
        self.current_depth -= 1

    def visit_While(self, node):
        self.current_depth += 1
        if self.current_depth > self.max_depth:
            self.max_depth = self.current_depth
        self.generic_visit(node)
        self.current_depth -= 1

def analyze_code(source_code):
    try:
        tree = ast.parse(source_code)
        visitor = ComplexityVisitor()
        visitor.visit(tree)
        return {"status": "success", "violations": visitor.violations}
    except SyntaxError as e:
        return {"status": "error", "message": str(e)}

if __name__ == '__main__':
    clean_code = "def simple_func():\n    if True:\n        pass"
    complex_code = "def deep_func():\n    if True:\n        for i in range(10):\n            while False:\n                if True:\n                    pass"
    res1 = analyze_code(clean_code)
    res2 = analyze_code(complex_code)
    assert len(res1["violations"]) == 0
    assert len(res2["violations"]) == 1
    print(json.dumps({"clean_violations": len(res1["violations"]), "complex_violations": len(res2["violations"])}))
