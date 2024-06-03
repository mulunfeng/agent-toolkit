# Agent Toolkit

A collection of useful tools for AI agents.

## Available Tools

| Tool | Description |
|------|-------------|
| WebTool | HTTP requests, web fetching |
| FileTool | Read, write, list files |
| CodeTool | Execute and lint code |
| DatabaseTool | SQLite queries |
| SearchTool | Pattern matching, file search |
| MathTool | Calculations, statistics |
| JSONTool | Parse and format JSON |
| APITool | Generic API calls |

## Installation
```bash
pip install agent-toolkit
```

## Usage
```python
from agent_toolkit import WebTool, FileTool

web = WebTool()
content = web.fetch("https://example.com")

file = FileTool()
file.write("output.txt", content)
```
