"""Code Tools"""
import subprocess

class CodeTool:
    def execute(self, code: str, lang: str = "python"):
        if lang == "python":
            return subprocess.run(["python3", "-c", code], capture_output=True)
        raise ValueError(f"Unsupported language: {lang}")
    
    def lint(self, code: str):
        # Basic linting
        return {"errors": [], "warnings": []}
