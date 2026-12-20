import ast
import json
import typing

class DeadBranchVisitor(ast.NodeVisitor):
    def __init__(self) -> None:
        self.dead_nodes: typing.List[str] = []

    def visit_If(self, node: ast.If) -> None:
        if isinstance(node.test, ast.Constant) and isinstance(node.test.value, bool):
            if node.test.value:
                self.dead_nodes.append(f"Unreachable else block at line {node.lineno}")
            else:
                self.dead_nodes.append(f"Unreachable body block at line {node.lineno}")
        self.generic_visit(node)

def analyze_code(source_code: str) -> str:
    try:
        tree = ast.parse(source_code)
        visitor = DeadBranchVisitor()
        visitor.visit(tree)
        return json.dumps({"violations": visitor.dead_nodes})
    except SyntaxError as e:
        return json.dumps({"error": str(e)})

if __name__ == '__main__':
    snippet_one = """
def sample():
    if True:
        x = 1
    else:
        x = 2
"""
    res_one = json.loads(analyze_code(snippet_one))
    assert len(res_one["violations"]) == 1

    snippet_two = """
def sample2():
    if False:
        y = 1
    else:
        y = 2
"""
    res_two = json.loads(analyze_code(snippet_two))
    assert len(res_two["violations"]) == 1

    print(json.dumps({"status": "SUCCESS", "checked": 2, "passed": True}))
