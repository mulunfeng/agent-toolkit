"""JSON Tools"""
import json

class JSONTool:
    def parse(self, text: str):
        return json.loads(text)
    
    def format(self, data: dict, indent: int = 2):
        return json.dumps(data, indent=indent)
    
    def extract(self, data: dict, path: str):
        keys = path.split(".")
        for key in keys:
            data = data.get(key)
            if data is None:
                return None
        return data
