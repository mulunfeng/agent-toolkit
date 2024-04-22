"""Math Tools"""
import math

class MathTool:
    def calculate(self, expression: str):
        try:
            return eval(expression)
        except Exception as e:
            return str(e)
    
    def statistics(self, data: list):
        return {
            "mean": sum(data) / len(data),
            "min": min(data),
            "max": max(data),
            "std": math.sqrt(sum((x - sum(data)/len(data))**2 for x in data) / len(data))
        }
