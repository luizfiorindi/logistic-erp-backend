import pytest
from src.domain.financeiro.plano_contas.plano_contas import PlanoContas
from src.domain.financeiro.plano_contas.plano_contas_repository import PlanoContasRepository
from src.domain.financeiro.plano_contas.plano_contas_repository_database import PlanoContasRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


@pytest.fixture(scope="module")
def connection():
    connection = PyodbcConnection()
    try:
        connection.execute("select 1", [])
    except:
        pytest.skip("Depende de rede e banco de dados", allow_module_level=True)
    return connection

def excluir(descricao:str, repository:PlanoContasRepository):
    plano_contas = repository.consultar_varios()
    if plano_contas is None:
        return
    for pc in plano_contas:
        if pc.descricao == descricao.upper():
            repository.excluir(pc.id)
    

def test_deve_salvar_um_plano_de_contas(connection):
    repository = PlanoContasRepositoryDataBase(connection)
    plano_contas = PlanoContas(-1, 1, "Plano teste", True, "SISTEMA")
    output = repository.salvar(plano_contas)
    excluir("Plano teste", repository)
    assert output is True

def test_deve_consultar_varios_plano_de_contas(connection):
    repository = PlanoContasRepositoryDataBase(connection)
    output = repository.consultar_varios()
    assert output is not None
    assert isinstance(output, list)
    assert isinstance(output[0], PlanoContas)
    
def test_deve_alterar_um_plano_de_contas(connection):
    repository = PlanoContasRepositoryDataBase(connection)
    plano_contas = PlanoContas(-1, 1, "Plano teste", True, "SISTEMA")
    repository.salvar(plano_contas)
    planos_contas = repository.consultar_varios()
    if planos_contas is None:
        assert False
    id = -1
    for pl in planos_contas:
        if pl.descricao == plano_contas.descricao:
            id = pl.id

    plano_contas = PlanoContas(id, 1, "Plano teste", False, "SISTEMA")
    output = repository.alterar(plano_contas)
    repository.excluir(id)
    assert output is True

def test_deve_consultar_um_plano_de_contas(connection):
    repository = PlanoContasRepositoryDataBase(connection)
    output = repository.consultar(2)
    assert output is not None
    assert isinstance(output, PlanoContas)

def test_nao_deve_consultar_um_plano_de_contas_nao_cadastrado(connection):
    repository = PlanoContasRepositoryDataBase(connection)
    output = repository.consultar(-1)
    assert output is None
