"""Database Tools"""
import sqlite3

class DatabaseTool:
    def __init__(self, db_path: str):
        self.conn = sqlite3.connect(db_path)
    
    def query(self, sql: str):
        cursor = self.conn.cursor()
        cursor.execute(sql)
        return cursor.fetchall()
    
    def insert(self, table: str, data: dict):
        columns = ",".join(data.keys())
        values = ",".join([f"'{v}'" for v in data.values()])
        self.conn.execute(f"INSERT INTO {table} ({columns}) VALUES ({values})")
        self.conn.commit()
