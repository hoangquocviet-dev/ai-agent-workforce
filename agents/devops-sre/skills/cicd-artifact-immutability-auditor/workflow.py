import json
import re
from dataclasses import dataclass
from typing import List

@dataclass
class AuditResult:
    file_path: str
    mutable_references: List[str]
    passed: bool

class ArtifactImmutabilityAuditor:
    MUTABLE_TAG_PATTERN = re.compile(
        r'(?:image|uses|artifact):\s+["\']?([a-zA-Z0-9_.-]+(?:/[a-zA-Z0-9_.-]+)*)(?::([a-zA-Z0-9_.-]+))?["\']?',
        re.IGNORECASE
    )

    APPROVED_MUTABLE_PREFIXES = ('localhost/', 'test/')

    def audit_pipeline(self, file_path: str, content: str) -> AuditResult:
        mutable_refs = []
        lines = content.splitlines()
        
        for line in lines:
            match = self.MUTABLE_TAG_PATTERN.search(line)
            if match:
                image = match.group(1)
                tag = match.group(2)
                
                if image.startswith(self.APPROVED_MUTABLE_PREFIXES):
                    continue
                
                # If it doesn't have a digest (@sha256:), then standard tags or version tags without shasum are mutable
                if '@sha256:' not in line:
                    mutable_refs.append(line.strip())

        return AuditResult(
            file_path=file_path,
            mutable_references=mutable_refs,
            passed=len(mutable_refs) == 0
        )

if __name__ == '__main__':
    auditor = ArtifactImmutabilityAuditor()
    
    sample_pipeline_insecure = """
    jobs:
      build:
        image: python:latest
      deploy:
        image: mycompany/app:v1
    """
    
    sample_pipeline_secure = """
    jobs:
      build:
        image: python@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
      deploy:
        image: mycompany/app@sha256:1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef
    """

    res1 = auditor.audit_pipeline(".github/workflows/ci.yml", sample_pipeline_insecure)
    res2 = auditor.audit_pipeline(".github/workflows/secure.yml", sample_pipeline_secure)

    assert res1.passed is False
    assert len(res1.mutable_references) == 2
    assert res2.passed is True

    output = {
        "status": "success",
        "audits": [
            {"file": res1.file_path, "passed": res1.passed, "mutable_count": len(res1.mutable_references)},
            {"file": res2.file_path, "passed": res2.passed, "mutable_count": len(res2.mutable_references)}
        ]
    }
    print(json.dumps(output, indent=2))
