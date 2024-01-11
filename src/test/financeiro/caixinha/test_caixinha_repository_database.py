import pytest
from src.domain.financeiro.caixinha.caixinha import Caixinha
from src.domain.financeiro.caixinha.caixinha_repository import CaixinhaRepository
from src.domain.financeiro.caixinha.caixinha_repository_database import CaixinhaRepositoryDataBase
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha import CategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository_database import CategoriaCaixinhaRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection
from datetime import datetime


@pytest.fixture(scope="module")
def connection():
    connection = PyodbcConnection()
    try:
        connection.execute("select 1", [])
    except:
        pytest.skip("Depende de rede e banco de dados", allow_module_level=True)
    return connection

@pytest.fixture(scope="module")
def get_categoria(connection):
    categoria_repository = CategoriaCaixinhaRepositoryDataBase(connection)
    categoria = CategoriaCaixinha(-1, "Categoria teste", True, "SISTEMA")
    categoria_repository.salvar(categoria)
    new_categoria = categoria_repository.consultar(-1, "Categoria teste")
    if new_categoria is None:
        return
    yield new_categoria.id
    categoria_repository.excluir(new_categoria.id)

def get_caixinha(desc:str, repository:CaixinhaRepository, id_categoria:int) -> Caixinha | None:
    caixinhas = repository.consultar_varios(id_categoria)
    if caixinhas is None:
        return None
    for caixinha in caixinhas:
        if caixinha.descricao == desc.upper():
            return caixinha    
    return None

def test_deve_salvar_um_caixinha(connection, get_categoria):
    repository = CaixinhaRepositoryDataBase(connection)
    id_categoria = get_categoria
    caixinha = Caixinha(-1, "teste caixinha", "C", 10.56, datetime(2024, 1, 10), id_categoria, "SISTEMA")
    output = repository.salvar(caixinha)
    con_caixinha = get_caixinha("teste caixinha", repository, id_categoria)
    if con_caixinha is None:
        assert False
    repository.excluir(con_caixinha.id)
    assert output == True
    assert con_caixinha.descricao == "TESTE CAIXINHA"
    assert con_caixinha.tipo == "C"
    assert con_caixinha.valor == 10.56

def test_nao_deve_salvar_um_caixinha_com_categoria_invalida(connection):
    repository = CaixinhaRepositoryDataBase(connection)
    id_categoria = 0
    caixinha = Caixinha(-1, "teste caixinha", "C", 10.56, datetime(2024, 1, 10), id_categoria, "SISTEMA")
    output = repository.salvar(caixinha)
    assert output is False

def test_deve_excluir_um_caixinha(connection, get_categoria):
    repository = CaixinhaRepositoryDataBase(connection)
    id_categoria = get_categoria
    caixinha = Caixinha(-1, "teste caixinha", "C", 10.56, datetime(2024, 1, 10), id_categoria, "SISTEMA")
    repository.salvar(caixinha)
    con_caixinha = get_caixinha("teste caixinha", repository, id_categoria)
    if con_caixinha is None:
        assert False
    output = repository.excluir(con_caixinha.id)
    output2 = get_caixinha("teste caixinha", repository, id_categoria)
    assert output is True
    assert output2 is None

def test_deve_consultar_varios_caixinhas(connection, get_categoria):
    repository = CaixinhaRepositoryDataBase(connection)
    id_categoria = get_categoria
    caixinha = Caixinha(-1, "teste caixinha", "C", 10.56, datetime(2024, 1, 10), id_categoria, "SISTEMA")
    repository.salvar(caixinha)
    output = repository.consultar_varios(id_categoria)
    if output is None:
        assert False
    con_caixinha = None
    for cx in output:
        if cx.descricao == caixinha.descricao:
            con_caixinha = cx
    assert con_caixinha is not None
    repository.excluir(con_caixinha.id)

def test_nao_deve_consultar_varios_caixinhas_sem_lancamentos(connection, get_categoria):
    repository = CaixinhaRepositoryDataBase(connection)
    id_categoria = get_categoria
    output = repository.consultar_varios(id_categoria)
    assert output is None

def test_deve_consultar_um_caixinha(connection, get_categoria):
    repository = CaixinhaRepositoryDataBase(connection)
    id_categoria = get_categoria
    caixinha = Caixinha(-1, "teste caixinha", "C", 10.56, datetime(2024, 1, 10), id_categoria, "SISTEMA")
    repository.salvar(caixinha)
    con_caixinha = get_caixinha(caixinha.descricao, repository, id_categoria)
    if con_caixinha is None:
        assert False
    output = repository.consultar(con_caixinha.id)
    repository.excluir(con_caixinha.id)
    assert output is not None
    assert output.descricao == caixinha.descricao
    assert output.valor == caixinha.valor

def test_nao_deve_consultar_um_caixinha_nao_cadastrado(connection):
    repository = CaixinhaRepositoryDataBase(connection)
    output = repository.consultar(0)
    assert output is None

def test_deve_alterar_um_caixinha(connection, get_categoria):
    repository = CaixinhaRepositoryDataBase(connection)
    id_categoria = get_categoria
    caixinha = Caixinha(-1, "teste caixinha", "C", 10.56, datetime(2024, 1, 10), id_categoria, "SISTEMA")
    repository.salvar(caixinha)
    con_caixinha = get_caixinha(caixinha.descricao, repository, id_categoria)
    if con_caixinha is None:
        assert False
    alt_caixinha = Caixinha(con_caixinha.id, "teste alterado", "C", 11.56, datetime(2024, 1, 10), con_caixinha.id_categoria, "sistema", con_caixinha.data_db)
    output = repository.alterar(alt_caixinha)
    output2 = repository.consultar(alt_caixinha.id)
    repository.excluir(alt_caixinha.id)
    assert output is True
    assert output2 is not None
    assert output2.descricao == alt_caixinha.descricao
    assert output2.valor == alt_caixinha.valor
