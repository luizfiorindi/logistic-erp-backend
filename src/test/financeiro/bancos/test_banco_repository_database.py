import pytest
from src.domain.financeiro.bancos.banco import Banco
from src.domain.financeiro.bancos.banco_repository_database import BancoRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


connection = PyodbcConnection()
try:
    isConnect = connection.execute("select 1", [])
except:
    isConnect = False
pytestmark = pytest.mark.skipif(isConnect == False, reason="Depende de rede e banco de dados")

def test_deve_salvar_um_banco_e_persistir_no_db():
    repository = BancoRepositoryDataBase(connection)
    banco = Banco(000, "Teste Banco", True)
    output = repository.salvar(banco)
    output2 = repository.consultar(000)
    output3 = repository.excluir(000)
    assert output
    assert output2 is not None
    assert output2.id == 000
    assert output2.nome == "Teste Banco"
    assert output3

def test_nao_deve_salvar_um_banco_ja_cadastrado():
    repository = BancoRepositoryDataBase(connection)
    banco = Banco(1, "Teste Banco", True)
    output = repository.salvar(banco)
    assert output == False

def test_deve_consultar_um_banco():
    repository = BancoRepositoryDataBase(connection)
    output = repository.consultar(1)
    assert output is not None
    assert output.id == 1

def test_nao_deve_consultar_um_banco_inexistente():
    repository = BancoRepositoryDataBase(connection)
    output = repository.consultar(0)
    assert output is None

def test_deve_alterar_um_banco():
    repository = BancoRepositoryDataBase(connection)
    banco = Banco(0, "Teste Banco", True)
    repository.salvar(banco)
    banco_alterado = Banco(0, "Teste Banco alterado", False)
    output = repository.alterar(banco_alterado)
    output2 = repository.consultar(0)
    repository.excluir(0)
    assert output
    assert output2 is not None
    assert output2.nome == "Teste Banco alterado"
    assert output2.ativo == False

def test_deve_consultar_varios_bancos():
    repository = BancoRepositoryDataBase(connection)
    output = repository.consultar_varios()
    assert output is not None
    assert isinstance(output, list)



