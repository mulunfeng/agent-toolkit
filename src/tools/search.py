"""Search Tools"""
import re

class SearchTool:
    def grep(self, pattern: str, text: str):
        return re.findall(pattern, text)
    
    def find_files(self, pattern: str, directory: str):
        import os
        results = []
        for root, dirs, files in os.walk(directory):
            for f in files:
                if re.match(pattern, f):
                    results.append(os.path.join(root, f))
        return results
