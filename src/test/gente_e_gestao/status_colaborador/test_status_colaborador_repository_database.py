import pytest
from src.domain.gente_e_gestao.status_colaborador.status_colaborador import StatusColaborador
from src.domain.gente_e_gestao.status_colaborador.status_colaborador_repository import StatusColaboradorRepository
from src.domain.gente_e_gestao.status_colaborador.status_colaborador_repository_database import StatusColaboradorRepositoryDatabase
from src.infra.database.pyodbc_connection import PyodbcConnection


@pytest.fixture(scope="module")
def connection():
    connection = PyodbcConnection()
    try:
        connection.query("select 1", [])
    except:
        pytest.skip("Depende de rede e banco de dados", allow_module_level=True)
    return connection

def excluir(descricao:str, repository:StatusColaboradorRepository) -> None:
    output = repository.consultar(-1, descricao.upper())
    if output is None:
        return
    repository.excluir(output.id)

class TestSalvar:
    def test_deve_salvar_um_status_colaborador(self, connection):
        repository = StatusColaboradorRepositoryDatabase(connection)
        status_colaborador = StatusColaborador(-1, "teste", True, True)
        output = repository.salvar(status_colaborador, "SISTEMA")
        excluir(status_colaborador.descricao, repository)
        assert output is True

class TestConsultar:
    def test_deve_consultar_um_status_colaborador(self, connection):
        repository = StatusColaboradorRepositoryDatabase(connection)
        status_colaborador = StatusColaborador(-1, "teste", True, True)
        repository.salvar(status_colaborador, "SISTEMA")
        output = repository.consultar(-1, status_colaborador.descricao)
        excluir(status_colaborador.descricao, repository)
        assert output is not None
        assert output.descricao == "TESTE"
        assert output.id > 0
        assert output.ativo is True
        assert output.recebe_salario is True

    def test_nao_deve_consultar_um_status_colaborador_nao_cadastrado(self, connection):
        repository = StatusColaboradorRepositoryDatabase(connection)
        output = repository.consultar(-1)
        assert output is None

class TestExcluir:
    def test_deve_excluir_um_status_colaborador(self, connection):
        repository = StatusColaboradorRepositoryDatabase(connection)
        status_colaborador = StatusColaborador(-1, "teste", True, True)
        repository.salvar(status_colaborador, "SISTEMA")
        output = repository.consultar(-1, status_colaborador.descricao)
        if output is None:
            assert False
        output2 = repository.excluir(output.id)
        assert output2 is True
    
class TestAlterar:
    def test_deve_alterar_um_status_colaborador(self, connection):
        repository = StatusColaboradorRepositoryDatabase(connection)
        status_colaborador = StatusColaborador(-1, "teste", True, True)
        repository.salvar(status_colaborador, "SISTEMA")
        output = repository.consultar(-1, status_colaborador.descricao)
        if output is None:
            assert False
        status_colaborado_alterado = StatusColaborador(output.id, output.descricao, False, False)
        output2 = repository.alterar(status_colaborado_alterado, "SISTEMA")
        output3 = repository.consultar(output.id)
        excluir(output.descricao, repository)
        assert output2 is True
        assert output3 is not None
        assert output3.id == output.id
        assert output3.descricao == output.descricao
        assert output3.ativo is False
        assert output3.recebe_salario is False

class TestConsultarVarios:
    def test_deve_consultar_varios_status_colaborador(self, connection):
        repository = StatusColaboradorRepositoryDatabase(connection)
        status_colaborador = StatusColaborador(-1, "teste", True, True)
        repository.salvar(status_colaborador, "SISTEMA")
        repository.salvar(status_colaborador, "SISTEMA")
        output = repository.consultar_varios()
        excluir(status_colaborador.descricao, repository)
        excluir(status_colaborador.descricao, repository)
        assert output is not None
        assert len(output) >= 2