import ast
import json
import re

class PartitionAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.tables = []

    def visit_Expr(self, node):
        if isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            text = node.value.value
            if 'CREATE TABLE' in text.upper():
                self.tables.append(text)
        self.generic_visit(node)

def analyze_schema(source_code: str) -> dict:
    tree = ast.parse(source_code)
    analyzer = PartitionAnalyzer()
    analyzer.visit(tree)
    
    hotspots = []
    for tbl in analyzer.tables:
        upper_tbl = tbl.upper()
        if 'PARTITION BY RANGE' in upper_tbl:
            if 'CREATED_AT' in upper_tbl or 'TIMESTAMP' in upper_tbl or 'DATE' in upper_tbl:
                if 'HASH' not in upper_tbl and 'MOD' not in upper_tbl:
                    hotspots.append({
                        "table": tbl.split('(')[0].strip(),
                        "risk": "Monotonic range partitioning detected on time-series column without composite hash. Prone to ingestion write hotspots."
                    })
    return {
        "tables_analyzed": len(analyzer.tables),
        "hotspot_warnings": hotspots,
        "status": "success"
    }

if __name__ == '__main__':
    sample_schema = '''
    "CREATE TABLE orders (id BIGINT, created_at TIMESTAMP, customer_id INT) PARTITION BY RANGE (created_at);"
    "CREATE TABLE audit_logs (log_id UUID, event_time TIMESTAMP) PARTITION BY RANGE (event_time) SUBPARTITION BY HASH (log_id);"
    '''
    try:
        result = analyze_schema(sample_schema)
        assert result["tables_analyzed"] == 2
        assert len(result["hotspot_warnings"]) == 1
        print(json.dumps(result))
    except Exception as e:
        print(json.dumps({"status": "error", "message": str(e)}))
