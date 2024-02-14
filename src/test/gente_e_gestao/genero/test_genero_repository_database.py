import pytest
from src.domain.gente_e_gestao.genero.genero import Genero
from src.domain.gente_e_gestao.genero.genero_repository import GeneroRepository
from src.domain.gente_e_gestao.genero.genero_repository_database import GeneroRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


@pytest.fixture(scope="module")
def connection():
    connection = PyodbcConnection()
    try:
        connection.query("select 1", [])
    except:
        pytest.skip("Depende de rede e banco de dados", allow_module_level=True)
    return connection

def excluir(descricao:str, repository:GeneroRepository):
    genero = repository.consultar(-1, descricao)
    if genero is None:
        return
    repository.excluir(genero.id)

def test_deve_salvar_um_genero(connection):
    repository = GeneroRepositoryDataBase(connection)
    genero = Genero(-1, "Teste", True)
    output = repository.salvar(genero, "SISTEMA")
    excluir(genero.descricao, repository)
    assert output == True

def test_deve_excluir_um_genero(connection):
    repository = GeneroRepositoryDataBase(connection)
    genero = Genero(-1, "Teste", True)
    repository.salvar(genero, "SISTEMA")
    cons_genero = repository.consultar(-1, genero.descricao)
    if cons_genero is None:
        assert False
    output = repository.excluir(cons_genero.id)
    assert output == True

def test_deve_consultar_um_genero(connection):
    repository = GeneroRepositoryDataBase(connection)
    genero = Genero(-1, "Teste", True)
    repository.salvar(genero, "SISTEMA")
    output = repository.consultar(-1, genero.descricao)
    if output is None:
        assert False
    output2 = repository.consultar(output.id)
    excluir(genero.descricao, repository)
    assert isinstance(output, Genero)
    assert output.descricao == genero.descricao
    assert isinstance(output2, Genero)
    assert output2.descricao == genero.descricao

def test_nao_deve_consultar_um_genero_nao_cadastrado(connection):
    repository = GeneroRepositoryDataBase(connection)
    output = repository.consultar(0)
    assert output is None

def test_deve_alterar_um_genero(connection):
    repository = GeneroRepositoryDataBase(connection)
    genero = Genero(-1, "teste", True)
    repository.salvar(genero, "SISTEMA")
    new_genero = repository.consultar(-1, genero.descricao)
    if new_genero is None:
        assert False
    genero_alterado = Genero(new_genero.id, new_genero.descricao, False)
    output = repository.alterar(genero_alterado, "SISTEMA")
    output2 = repository.consultar(genero_alterado.id)
    excluir(genero_alterado.descricao, repository)
    assert output == True
    assert output2 is not None
    assert output2.ativo == False

def test_deve_consultar_varios_generos(connection):
    repository = GeneroRepositoryDataBase(connection)
    genero = Genero(-1, "teste", True)
    repository.salvar(genero, "SISTEMA")
    repository.salvar(genero, "SISTEMA")
    output = repository.consultar_varios()
    excluir(genero.descricao, repository)
    excluir(genero.descricao, repository)
    assert output is not None
    assert len(output) >= 2
    assert isinstance(output[0], Genero)
    assert isinstance(output[0].ativo, bool)
    assert output[0].id > 0
