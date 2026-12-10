import ast
import json
import dataclasses
from typing import List, Dict, Any

@dataclasses.dataclass
class PartitionBoundary:
    param_name: str
    min_val: float
    max_val: float
    boundaries: List[float]

class BoundaryVisitor(ast.NodeVisitor):
    def __init__(self) -> None:
        self.partitions: List[PartitionBoundary] = []

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        doc = ast.get_docstring(node)
        if doc:
            for line in doc.splitlines():
                if "range:" in line.lower():
                    parts = line.split(":")
                    if len(parts) >= 2:
                        name = node.name
                        try:
                            nums = [float(n.strip()) for n in parts[1].split("..") if n.strip().replace(".", "", 1).isdigit()]
                            if len(nums) == 2:
                                mn, mx = nums[0], nums[1]
                                b_vals = [mn - 1, mn, (mn + mx) / 2, mx, mx + 1]
                                self.partitions.append(PartitionBoundary(param_name=name, min_val=mn, max_val=mx, boundaries=b_vals))
                        except Exception:
                            pass
        self.generic_visit(node)

def analyze_source_code(source: str) -> str:
    try:
        tree = ast.parse(source)
        visitor = BoundaryVisitor()
        visitor.visit(tree)
        res = [dataclasses.asdict(p) for p in visitor.partitions]
        return json.dumps({"status": "success", "partitions": res})
    except Exception as e:
        return json.dumps({"status": "error", "message": str(e)})

if __name__ == '__main__':
    sample_code = '''
def compute_tax(amount):
    """
    Calculate tax based on amount.
    Range: 0.0..1000.0
    """
    return amount * 0.1
'''
    output = analyze_source_code(sample_code)
    data = json.loads(output)
    assert data["status"] == "success"
    assert len(data["partitions"]) == 1
    assert data["partitions"][0]["min_val"] == 0.0
    assert data["partitions"][0]["max_val"] == 1000.0
    print(json.dumps({"success": True, "analyzed_functions": len(data["partitions"])}))
