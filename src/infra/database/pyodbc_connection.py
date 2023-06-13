from src.infra.database.database_connection import Connection
from src.domain.assets.environ_variables import EnvironVariables
from src.domain.assets.log_config import LOGConfig
import pyodbc # type: ignore
import logging


class PyodbcConnection(Connection):
    def __init__(self) -> None:
        env_var = EnvironVariables()
        driver = env_var.driver
        server = env_var.server
        data_base = env_var.database
        uid = env_var.uid
        pwd = env_var.pwd
        path_log = env_var.base_path_log + "database.log"
        self.log = LOGConfig(path_log).get_log(__name__)
        self.str_conn = f"DRIVER={driver};SERVER={server};DATABASE={data_base};UID={uid};PWD={pwd}"
        self.conn = pyodbc.connect(self.str_conn, timeout=2)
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
            self.log.error(f"Execute Erro: {e}")
            return False
        return True

    def close(self) -> None:
        self.conn.close()
