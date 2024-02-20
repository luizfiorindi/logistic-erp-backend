import pytest
from src.domain.gente_e_gestao.tipo_conta.tipo_conta import TipoConta
from src.domain.gente_e_gestao.tipo_conta.tipo_conta_repository_database import TipoContaRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


@pytest.fixture(scope="module")
def connection():
    connection = PyodbcConnection()
    try:
        connection.query("select 1", [])
    except:
        pytest.skip("Depende de rede e banco de dados", allow_module_level=True)
    return connection

def excluir(connection, id:int, desc:str = "") -> None:
    repository = TipoContaRepositoryDataBase(connection)
    tipo_conta = None
    if id > 0:
        tipo_conta = repository.consultar(id)
    else:
        tipo_conta = repository.consultar(id, desc)
    if tipo_conta is not None:
        repository.excluir(tipo_conta.id)

def test_deve_salvar_um_tipo_de_conta(connection):
    repository = TipoContaRepositoryDataBase(connection)
    tipo_conta = TipoConta(-1, "teste", True)
    output = repository.salvar(tipo_conta, "SISTEMA")
    excluir(connection, tipo_conta.id, tipo_conta.descricao)
    assert output is True

def test_deve_excluir_um_tipo_de_conta(connection):
    repository = TipoContaRepositoryDataBase(connection)
    tipo_conta = TipoConta(-1, "teste", True)
    repository.salvar(tipo_conta, "SISTEMA")
    cons_tipo_conta = repository.consultar(-1, tipo_conta.descricao)
    if cons_tipo_conta is None:
        assert False
    output = repository.excluir(cons_tipo_conta.id)
    assert output is True

def test_deve_alterar_um_tipo_de_conta(connection):
    repository = TipoContaRepositoryDataBase(connection)
    tipo_conta = TipoConta(-1, "teste", True)
    repository.salvar(tipo_conta, "SISTEMA")
    cons_tipo_conta = repository.consultar(-1, tipo_conta.descricao)
    if cons_tipo_conta is None:
        assert False
    new_tipo_conta = TipoConta(cons_tipo_conta.id, cons_tipo_conta.descricao, False)
    output = repository.alterar(new_tipo_conta, "SISTEMA")
    excluir(connection, cons_tipo_conta.id)
    assert output is True

def test_deve_consultar_um_tipo_de_conta_por_id(connection):
    repository = TipoContaRepositoryDataBase(connection)
    tipo_conta = TipoConta(-1, "teste", True)
    repository.salvar(tipo_conta, "SISTEMA")
    cons_tipo_conta = repository.consultar(-1, tipo_conta.descricao)
    if cons_tipo_conta is None:
        assert False
    output = repository.consultar(cons_tipo_conta.id)
    excluir(connection, cons_tipo_conta.id)
    assert output is not None
    assert output.ativo == True
    assert output.descricao == "TESTE"

def test_deve_consultar_um_tipo_de_conta_por_descricao(connection):
    repository = TipoContaRepositoryDataBase(connection)
    tipo_conta = TipoConta(-1, "teste", True)
    repository.salvar(tipo_conta, "SISTEMA")
    output = repository.consultar(-1, tipo_conta.descricao)
    excluir(connection, -1, tipo_conta.descricao)
    assert output is not None
    assert output.ativo == True
    assert output.descricao == "TESTE"

def test_nao_deve_consultar_um_tipo_de_conta_nao_cadastrado(connection):
    repository = TipoContaRepositoryDataBase(connection)
    output = repository.consultar(-1, "")
    assert output is None

def test_deve_consultar_varios_tipo_de_conta(connection):
    repository = TipoContaRepositoryDataBase(connection)
    tipo_conta = TipoConta(-1, "teste", True)
    repository.salvar(tipo_conta, "SISTEMA")
    repository.salvar(tipo_conta, "SISTEMA")
    output = repository.consultar_varios()
    excluir(connection, -1, tipo_conta.descricao)
    excluir(connection, -1, tipo_conta.descricao)
    assert output is not None
    assert len(output) > 1
