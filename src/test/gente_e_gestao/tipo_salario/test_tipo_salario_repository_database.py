import pytest

from src.domain.gente_e_gestao.tipo_salario.tipo_salario import TipoSalario
from src.domain.gente_e_gestao.tipo_salario.tipo_salario_repository_database import TipoSalarioRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


@pytest.fixture(scope="module")
def connection():
    connection = PyodbcConnection()
    try:
        connection.query("select 1", [])
    except:
        pytest.skip("Depende de rede e banco de dados", allow_module_level=True)
    return connection

def excluir(desc:str, repository:TipoSalarioRepositoryDataBase):
    output = repository.consultar(-1, desc.upper())
    if output is None:
        return
    repository.excluir(output.id)

ID_USUARIO = "SISTEMA"

class TestSalvar:
    def test_deve_salvar_um_tipo_de_salario(self, connection):
        repository = TipoSalarioRepositoryDataBase(connection)
        tipo_salario = TipoSalario(-1, "teste", True)
        output = repository.salvar(tipo_salario, ID_USUARIO)
        excluir(tipo_salario.descricao, repository)
        assert output is True

class TestConsultar:
    def test_deve_consultar_um_tipo_de_salario(self, connection):
        repository = TipoSalarioRepositoryDataBase(connection)
        tipo_salario = TipoSalario(-1, "teste", True)
        repository.salvar(tipo_salario, ID_USUARIO)
        output = repository.consultar(-1, tipo_salario.descricao)
        excluir(tipo_salario.descricao, repository)
        assert output is not None
        assert output.descricao == tipo_salario.descricao
        assert output.ativo == tipo_salario.ativo
    
    def test_nao_deve_consultar_um_tipo_salario_nao_cadastrado(self, connection):
        repository = TipoSalarioRepositoryDataBase(connection)
        output = repository.consultar(-1, "")
        assert output is None

class TestExcluir:
    def test_deve_excluir_um_tipo_salario(self, connection):
        repository = TipoSalarioRepositoryDataBase(connection)
        tipo_salario = TipoSalario(-1, "teste", True)
        repository.salvar(tipo_salario, ID_USUARIO)
        output = repository.consultar(-1, tipo_salario.descricao)
        if output is None:
            assert False
        output2 = repository.excluir(output.id)
        assert output2 is True
    
class TestAlterar:
    def test_deve_alterar_um_tipo_de_salario(self, connection):
        repository = TipoSalarioRepositoryDataBase(connection)
        tipo_salario = TipoSalario(-1, "teste", True)
        repository.salvar(tipo_salario, ID_USUARIO)
        output = repository.consultar(-1, tipo_salario.descricao)
        if output is None:
            assert False
        tipo_salario_alterado = TipoSalario(output.id, output.descricao, False)
        output2 = repository.alterar(tipo_salario_alterado, ID_USUARIO)
        output3 = repository.consultar(tipo_salario_alterado.id)
        repository.excluir(tipo_salario_alterado.id)
        assert output2 is True
        assert output3 is not None
        assert output3.id == tipo_salario_alterado.id
        assert output3.descricao == tipo_salario_alterado.descricao
        assert output3.ativo == tipo_salario_alterado.ativo

class TestConsultarVarios:
    def test_deve_consultar_varios_tipo_salario(self, connection):
        repository = TipoSalarioRepositoryDataBase(connection)
        tipo_salario = TipoSalario(-1, "teste", True)
        repository.salvar(tipo_salario, ID_USUARIO)
        repository.salvar(tipo_salario, ID_USUARIO)
        output = repository.consultar_varios()
        excluir(tipo_salario.descricao, repository)
        excluir(tipo_salario.descricao, repository)
        assert output is not None
        assert len(output) >= 2