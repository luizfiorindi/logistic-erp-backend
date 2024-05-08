from src.infra.database.database_connection import Connection
from src.domain.assets.environ_variables import EnvironVariables
from src.domain.assets.log_config import LOGConfig
import pyodbc  # type: ignore


class PyodbcConnection(Connection):
    def __init__(self) -> None:
        env_var = EnvironVariables()
        driver = env_var.driver
        server = env_var.server
        data_base = env_var.database
        uid = env_var.uid
        pwd = env_var.pwd
        self.log = LOGConfig().get_log(__name__)
        self.str_conn = f"DRIVER={driver};SERVER={server};DATABASE={data_base};UID={uid};PWD={pwd}"
        super().__init__()

    def query(self, statement: str, params: list):
        with pyodbc.connect(self.str_conn, timeout=0, autocommit=True) as conn:
            cursor = conn.cursor()
            return cursor.execute(statement, params).fetchall()
       
    def execute(self, statement: str, params: list) -> bool:
        conn = pyodbc.connect(self.str_conn, timeout=0)
        try:
            cursor = conn.cursor()
            cursor.execute(statement, params)
            conn.commit()
            conn.close()
        except Exception as e:
            conn.rollback()
            conn.close()
            self.log.error(f"Execute Erro: {e}")
            return False
        return True
