import pytest
from src.infra.database.pyodbc_connection import PyodbcConnection


@pytest.fixture(scope="module")
def connection():
    try:
        conn = PyodbcConnection()
    except Exception:
        pytest.skip("Depende de conexão de rede e banco", allow_module_level=True)
    return conn


def test_deve_testar_a_conexao_com_o_banco(connection):
    conn: PyodbcConnection = connection  # type: ignore
    rows = conn.query("select dat = DATEDIFF(DAY, ? , ?)",["20230501", "20230511"])
    for row in rows:
        assert row.dat == 10


def test_deve_testar_um_execute_e_falhar(connection):
    conn: PyodbcConnection = connection  # type:ignore
    retorno = conn.execute("insert tb_nao_existe", ["teste"])
    assert retorno is False
