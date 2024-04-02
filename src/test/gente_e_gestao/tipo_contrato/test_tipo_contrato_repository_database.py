import pytest

from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato import TipoContrato
from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato_repository import TipoContratoRepository
from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato_repository_database import TipoContratoRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


@pytest.fixture(scope="module")
def connection():
    connection = PyodbcConnection()
    try:
        connection.query("select 1", [])
    except:
        pytest.skip("Depende de rede e banco de dados", allow_module_level=True)
    return connection

ID_USUARIO = "SISTEMA"

def excluir(desc:str, repository:TipoContratoRepository) -> None:
    output = repository.consultar_varios()
    if output is None:
        return
    for tc in output:
        if tc.descricao == desc.upper():
            repository.excluir(tc.id)

class TestSalvar:
    def test_deve_salvar_um_tipo_de_contrato(self, connection):
        repository = TipoContratoRepositoryDataBase(connection)
        tipo_contrato = TipoContrato(-1, "teste", True)
        output = repository.salvar(tipo_contrato, ID_USUARIO)
        excluir(tipo_contrato.descricao, repository)
        assert output is True

class TestConsultar:
    def test_deve_consultar_um_tipo_de_contrato(self, connection):
        repository = TipoContratoRepositoryDataBase(connection)
        tipo_contrato = TipoContrato(-1, "teste", True)
        repository.salvar(tipo_contrato, ID_USUARIO)
        output = repository.consultar(-1, tipo_contrato.descricao)
        excluir(tipo_contrato.descricao, repository)
        assert output is not None
        assert output.descricao == tipo_contrato.descricao
    
    def test_nao_deve_consultar_um_tipo_de_contrato_nao_cadastrado(self, connection):
        repository = TipoContratoRepositoryDataBase(connection)
        output = repository.consultar(-1, "")
        assert output is None

class TestExcluir:
    def test_deve_excluir_um_tipo_de_contrato(self, connection):
        repository = TipoContratoRepositoryDataBase(connection)
        tipo_contrato = TipoContrato(-1, "teste", True)
        repository.salvar(tipo_contrato, ID_USUARIO)
        cons_tc = repository.consultar(-1, tipo_contrato.descricao)
        if cons_tc is None:
            assert False
        output = repository.excluir(cons_tc.id)
        assert output is True

class TestAlterar:
    def test_deve_alterar_um_tipo_de_contrato(self, connection):
        repository = TipoContratoRepositoryDataBase(connection)
        tipo_contrato = TipoContrato(-1, "teste", True)
        repository.salvar(tipo_contrato, ID_USUARIO)
        cons_tc = repository.consultar(-1, tipo_contrato.descricao)
        if cons_tc is None:
            assert False
        tc_alterado = TipoContrato(cons_tc.id, cons_tc.descricao, False)
        output = repository.alterar(tc_alterado, ID_USUARIO)
        output2 = repository.consultar(tc_alterado.id)
        excluir(tc_alterado.descricao, repository)
        assert output is True
        assert output2 is not None
        assert output2.ativo == tc_alterado.ativo
        assert output2.id == tc_alterado.id

class TestConsultarVarios:
    def test_deve_consultar_varios_tipo_de_contrato(self, connection):
        repository = TipoContratoRepositoryDataBase(connection)
        tipo_contrato = TipoContrato(-1, "teste", True)
        repository.salvar(tipo_contrato, ID_USUARIO)
        repository.salvar(tipo_contrato, ID_USUARIO)
        repository.salvar(tipo_contrato, ID_USUARIO)
        output = repository.consultar_varios()
        excluir(tipo_contrato.descricao, repository)
        assert output is not None
        assert len(output) >= 3