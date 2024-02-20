"""File Tools"""
import os

class FileTool:
    def read(self, path: str):
        with open(path, 'r') as f:
            return f.read()
    
    def write(self, path: str, content: str):
        with open(path, 'w') as f:
            f.write(content)
    
    def list_dir(self, path: str):
        return os.listdir(path)
