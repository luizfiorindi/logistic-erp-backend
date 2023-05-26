from src.infra.database.pyodbc_connection import PyodbcConnection
import pytest


@pytest.mark.skip(reason="Depende de conexão de rede e banco")
def test_deve_testar_a_conexao_com_o_banco():
    conn = PyodbcConnection()
    rows = conn.query("select dat = DATEDIFF(DAY, ? , ?)",["20230501", "20230511"])
    for row in rows:
        assert row.dat == 10
        