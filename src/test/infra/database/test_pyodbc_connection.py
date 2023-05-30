import pytest
from src.infra.database.pyodbc_connection import PyodbcConnection


def test_deve_testar_a_conexao_com_o_banco():
    try:
        conn = PyodbcConnection()
    except:
        pytest.skip("Depende de conexão de rede e banco")
    rows = conn.query("select dat = DATEDIFF(DAY, ? , ?)",["20230501", "20230511"])
    for row in rows:
        assert row.dat == 10
        