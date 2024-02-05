"""Web Tools"""
import requests

class WebTool:
    def fetch(self, url: str):
        return requests.get(url).text
    
    def post(self, url: str, data: dict):
        return requests.post(url, json=data).json()
