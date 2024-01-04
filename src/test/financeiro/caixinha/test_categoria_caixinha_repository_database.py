import pytest
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha import CategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository import CategoriaCaixinhaRepository
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository_database import CategoriaCaixinhaRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


@pytest.fixture(scope="module")
def connection():
    connection = PyodbcConnection()
    try:
        connection.execute("select 1", [])
    except:
        pytest.skip("Depende de rede e banco de dados", allow_module_level=True)
    return connection

def excluir(desc:str, repository:CategoriaCaixinhaRepository):
    categoria = repository.consultar(id=0, desc=desc)
    if categoria is not None:
        repository.excluir(categoria.id)

def test_deve_salvar_uma_categoria(connection):
    repository = CategoriaCaixinhaRepositoryDataBase(connection)
    categoria = CategoriaCaixinha(-1, "Categoria Teste", True, "sistema")
    output = repository.salvar(categoria)
    excluir(categoria.descricao, repository)
    assert output is True

def test_deve_consultar_uma_categoria(connection):
    repository = CategoriaCaixinhaRepositoryDataBase(connection)
    new_categoria = CategoriaCaixinha(-1, "CATEGORIA TESTE", True, "SISTEMA")
    repository.salvar(new_categoria)
    categoria = repository.consultar(id=0, desc="CATEGORIA TESTE")
    if categoria is not None:
        excluir(categoria.descricao, repository)
    assert categoria is not None
    assert categoria.descricao == "CATEGORIA TESTE"
    assert categoria.ativo == True

def test_nao_deve_consultar_uma_categoria_nao_cadastrada(connection):
    repository = CategoriaCaixinhaRepositoryDataBase(connection)
    output = repository.consultar(id=0)
    assert output is None

def test_deve_alterar_uma_categoria(connection):
    repository = CategoriaCaixinhaRepositoryDataBase(connection)
    new_categoria = CategoriaCaixinha(-1, "CATEGORIA TESTE", True, "SISTEMA")
    repository.salvar(new_categoria)
    categoria = repository.consultar(id=0, desc="CATEGORIA TESTE")
    if categoria is None:
        assert False
    alt_categoria = CategoriaCaixinha(categoria.id, "CATEGORIA TESTE ALTERADA", False, "SISTEMA")
    output = repository.alterar(alt_categoria)
    cons_categoria = repository.consultar(id=categoria.id)
    if cons_categoria is not None:
        excluir(cons_categoria.descricao, repository)
    assert output is True
    assert cons_categoria is not None
    assert cons_categoria.descricao == "CATEGORIA TESTE ALTERADA"
    assert cons_categoria.ativo == False

def test_deve_consultar_varias_categorias(connection):
    repository = CategoriaCaixinhaRepositoryDataBase(connection)
    categoria1 = CategoriaCaixinha(-1, "CATEGORIA TESTE 1", True, "SISTEMA")
    categoria2 = CategoriaCaixinha(-1, "CATEGORIA TESTE 2", True, "SISTEMA")
    repository.salvar(categoria1)
    repository.salvar(categoria2)
    categorias = repository.consultar_varios()
    excluir(categoria1.descricao, repository)
    excluir(categoria2.descricao, repository)
    assert categorias is not None
    assert len(categorias) > 1
    assert isinstance(categorias[0].descricao, str)
    assert isinstance(categorias[0].ativo, bool)