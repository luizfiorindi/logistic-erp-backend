import pytest

from src.domain.financeiro.status_contas_pagar.status_contas_pagar import StatusContasPagar
from src.domain.financeiro.status_contas_pagar.status_contas_pagar_repository import StatusContasPagarRepository
from src.domain.financeiro.status_contas_pagar.status_contas_pagar_repository_database import StatusContasPagarRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


@pytest.fixture(scope="module")
def connection():
    connection = PyodbcConnection()
    try:
        connection.execute("select 1", [])
    except:
        pytest.skip("Depende de rede e banco de dados", allow_module_level=True)
    return connection

@pytest.fixture
def repository(connection):
    return StatusContasPagarRepositoryDataBase(connection)

def excluir(descricao:str, repository:StatusContasPagarRepository):
    status_cp_list = repository.consultar_varios()
    if status_cp_list is None:
        return
    for e in status_cp_list:
        if e.descricao == descricao.upper():
            repository.excluir(e.id)

ID_USUARIO = "SISTEMA"


class TestSalvar:
    def test_deve_salvar_um_status_contas_pagar(self, repository:StatusContasPagarRepository):
        status_cp = StatusContasPagar(-1, "teste", True)
        output = repository.salvar(status_cp, ID_USUARIO)
        excluir(status_cp.descricao, repository)
        assert output is True
    
class TestConsultar:
    def test_deve_consultar_um_status_contas_pagar(self, repository:StatusContasPagarRepository):
        status_cp = StatusContasPagar(-1, "teste", True)
        repository.salvar(status_cp, ID_USUARIO)
        output = repository.consultar(-1, status_cp.descricao)
        excluir(status_cp.descricao, repository)
        assert output is not None
        assert output.descricao == status_cp.descricao
        assert output.ativo == status_cp.ativo

    def test_nao_deve_consultar_um_status_contas_pagar_nao_cadastrado(self, repository:StatusContasPagarRepository):
        output = repository.consultar(-1, "")
        assert output is None
    
class TestAlterar:
    def test_deve_alterar_um_status_contas_pagar(self, repository:StatusContasPagarRepository):
        status_cp = StatusContasPagar(-1, "teste", True)
        repository.salvar(status_cp, ID_USUARIO)
        cons_status_cp = repository.consultar(-1, status_cp.descricao)
        if cons_status_cp is None:
            assert False
        alter_status_cp = StatusContasPagar(cons_status_cp.id, "teste2", False)
        output = repository.alterar(alter_status_cp, ID_USUARIO)
        output2 = repository.consultar(alter_status_cp.id, "")
        excluir(alter_status_cp.descricao, repository)
        assert output is True
        assert isinstance(output2, StatusContasPagar)
        assert output2.id == alter_status_cp.id
        assert output2.descricao == alter_status_cp.descricao
        assert output2.ativo == alter_status_cp.ativo

class TestExcluir:
    def test_deve_excluir_um_status_contas_pagar(self, repository:StatusContasPagarRepository):
        status_cp = StatusContasPagar(-1, "teste", True)
        repository.salvar(status_cp, ID_USUARIO)
        cons_status_cp = repository.consultar(-1, status_cp.descricao)
        if cons_status_cp is None:
            assert False
        output = repository.excluir(cons_status_cp.id)
        assert output is True

class TestConsultarVarios:
    def test_deve_excluir_um_status_contas_pagar(self, repository:StatusContasPagarRepository):
        status_cp = StatusContasPagar(-1, "teste", True)
        repository.salvar(status_cp, ID_USUARIO)
        repository.salvar(status_cp, ID_USUARIO)
        repository.salvar(status_cp, ID_USUARIO)
        output = repository.consultar_varios()
        excluir(status_cp.descricao, repository)
        assert output is not None
        assert len(output) >= 3
