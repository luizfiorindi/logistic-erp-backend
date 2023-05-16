from src.infra.database.database_connection import Connection
from dotenv import load_dotenv
import pyodbc # type: ignore
import os

load_dotenv()

class PyodbcConnection(Connection):
    def __init__(self) -> None:
        driver = os.environ["DRIVER"]
        server = os.environ["SERVER"]
        data_base = os.environ["DATABASE"]
        uid = os.environ["UID"]
        pwd = os.environ["PWD"]
        self.str_conn = f"DRIVER={driver};SERVER={server};DATABASE={data_base};UID={uid};PWD={pwd}"
        self.conn = pyodbc.connect(self.str_conn)
        super().__init__()

    def query(self, statement: str, params: list):
        with self.conn.cursor() as cursor:
            cursor.execute(statement, params)
            row = cursor.fetchall()
            return row
        
    def execute(self, statement: str, params: list) -> bool:
        try:
            cursor = self.conn.cursor()
            cursor.execute(statement, params)
            cursor.commit()
        except Exception as e:
            cursor.rollback()
            print(e)
            return False
        return True

    def close(self) -> None:
        self.conn.close()