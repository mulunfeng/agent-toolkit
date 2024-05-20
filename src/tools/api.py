"""API Tools"""
import requests

class APITool:
    def call(self, method: str, url: str, headers: dict = None, data: dict = None):
        response = requests.request(method, url, headers=headers, json=data)
        return {
            "status": response.status_code,
            "body": response.json() if response.headers.get("content-type", "").includes("json") else response.text
        }
