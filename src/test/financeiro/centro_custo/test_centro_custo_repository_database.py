import pytest
from src.domain.financeiro.centro_custo.centro_custo import CentroCusto
from src.domain.financeiro.centro_custo.centro_custo_repository import CentroCustoRepository
from src.domain.financeiro.centro_custo.centro_custo_repository_database import CentroCustoRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


@pytest.fixture(scope="module")
def connection():
    connection = PyodbcConnection()
    try:
        connection.execute("select 1", [])
    except Exception:
        pytest.skip("Depende de rede e banco de dados", allow_module_level=True)
    return connection

def excluir(descricao:str) -> None:
    connection = PyodbcConnection()
    repository = CentroCustoRepositoryDataBase(connection)
    output = repository.consultar_varios()
    if output is None:
        return
    for cc in output:
        if cc.descricao == descricao:
            repository.excluir(cc)

def test_deve_salvar_um_centro_de_custo(connection):
    repository = CentroCustoRepositoryDataBase(connection)
    cc = CentroCusto(-1, "Centro Teste", True, "SISTEMA")
    output = repository.salvar(cc)
    excluir(cc.descricao)
    assert output == True

def test_deve_consultar_varios_centro_de_custo(connection):
    repository = CentroCustoRepositoryDataBase(connection)
    output = repository.consultar_varios()
    assert isinstance(output, list)
    assert isinstance(output[0], CentroCusto)

def test_deve_alterar_um_centro_de_custo(connection):
    repository = CentroCustoRepositoryDataBase(connection)
    cc = CentroCusto(-1, "Centro Teste", True, "SISTEMA")
    repository.salvar(cc)
    ccs = repository.consultar_varios()
    id_cc = -1
    if ccs is None:
        assert False
    for value in ccs:
        if value.descricao == cc.descricao:
            id_cc = value.id
    cc_alterado = CentroCusto(id_cc, "Centro Teste", False, "SISTEMA")
    output = repository.alterar(cc_alterado)
    output2 = repository.consultar(cc_alterado.id)
    excluir(cc_alterado.descricao)
    assert output == True
    assert output2 is not None
    assert output2.id == cc_alterado.id
    assert output2.ativo == False

def test_deve_consultar_um_centro_de_custo(connection):
    repository = CentroCustoRepositoryDataBase(connection)
    cc = CentroCusto(-1, "Centro Teste", True, "SISTEMA")
    repository.salvar(cc)
    ccs = repository.consultar_varios()
    id_cc = -1
    if ccs is None:
        assert False
    for value in ccs:
        if value.descricao == cc.descricao:
            id_cc = value.id
    output = repository.consultar(id_cc)
    excluir(cc.descricao)
    assert output is not None
    assert output.descricao == cc.descricao
    assert output.ativo == cc.ativo

def test_nao_deve_consultar_um_centro_de_custo_nao_cadastrado(connection):
    repository = CentroCustoRepositoryDataBase(connection)
    output = repository.consultar(-1)
    assert output is None

def test_deve_consultar_varios_centros_de_custo(connection):
    repository = CentroCustoRepositoryDataBase(connection)
    output = repository.consultar_varios()
    assert output is not None
    assert len(output) > 0
    assert isinstance(output[0], CentroCusto)