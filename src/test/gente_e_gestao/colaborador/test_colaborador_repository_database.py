from datetime import date
import pytest

from src.domain.gente_e_gestao.colaborador.colaborador import Colaborador
from src.domain.gente_e_gestao.colaborador.colaborador_repository import ColaboradorRepository
from src.domain.gente_e_gestao.colaborador.colaborador_repository_database import ColaboradorRepositoryDataBase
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

@pytest.fixture
def colaborador_default() -> Colaborador:
    return Colaborador(nome="teste", 
                       cpf="77409271043",
                       rg="1234",
                       data_nascimento= date(1980, 1, 1),
                       agencia=101,
                       digito_agencia=1,
                       conta=1002,
                       digito_conta=0,
                       adiantamento=True,
                       conta_pj=True,
                       cnpj_pj="24570694000160",
                       chave_pix='teste@teste.com',
                      )


def excluir(nome:str, repository:ColaboradorRepository) -> None:
    colaboradores = repository.consultar_varios(nome=nome)
    if colaboradores is None:
        return
    for colaborador in colaboradores:
        repository.excluir(colaborador.id)

class TestSalvar:
    def test_deve_salvar_um_colaborador(self, connection, colaborador_default):
        repository = ColaboradorRepositoryDataBase(connection)
        output = repository.salvar(colaborador=colaborador_default, id_usuario=ID_USUARIO)
        excluir(colaborador_default.nome, repository)
        assert output is True
        
class TestConsultarVarios:
    def test_deve_consultar_varios_colaboradores(self, connection, colaborador_default):
        repository = ColaboradorRepositoryDataBase(connection)
        repository.salvar(colaborador=colaborador_default, id_usuario=ID_USUARIO)
        repository.salvar(colaborador=colaborador_default, id_usuario=ID_USUARIO)
        output = repository.consultar_varios()
        excluir(nome=colaborador_default.nome, repository=repository)
        assert output is not None
        assert len(output) >= 2

    def test_deve_consultar_varios_colaboradores_por_nome(self, connection, colaborador_default):
        repository = ColaboradorRepositoryDataBase(connection)
        repository.salvar(colaborador=colaborador_default, id_usuario=ID_USUARIO)
        output = repository.consultar_varios(nome=colaborador_default.nome)
        excluir(nome=colaborador_default.nome, repository=repository)
        assert output is not None
        assert len(output) >= 1
        assert output[0].nome == colaborador_default.nome

    def test_deve_consultar_varios_colaboradores_por_cpf(self, connection):
        colaborador = Colaborador(nome="teste", cpf="79659736002")
        repository = ColaboradorRepositoryDataBase(connection)
        repository.salvar(colaborador=colaborador, id_usuario=ID_USUARIO)
        output = repository.consultar_varios(cpf=colaborador.cpf)
        excluir(nome=colaborador.nome, repository=repository)
        assert output is not None
        assert len(output) >=1
        assert output[0].cpf == colaborador.cpf

    def test_nao_deve_consultar_varios_colaboradores_nao_cadastrados(self, connection):
        repository = ColaboradorRepositoryDataBase(connection)
        output = repository.consultar_varios(nome="nao cadastrado")
        assert output is None

class TestConsultar:
    def test_deve_consultar_um_colaborador(self, connection, colaborador_default):
        repository = ColaboradorRepositoryDataBase(connection)
        repository.salvar(colaborador_default, ID_USUARIO)
        output1 = repository.consultar_varios()
        if output1 is None:
            assert False
        colaborador1 = output1[0]
        output2 = repository.consultar(colaborador1.id)
        excluir(colaborador1.nome, repository)
        assert output2 is not None
        assert output2.id == colaborador1.id
    
    def test_nao_deve_consultar_um_colaborador_nao_cadastrado(self, connection):
        repository = ColaboradorRepositoryDataBase(connection)
        output = repository.consultar(-1)
        assert output is None

class TestAlterar:
    def test_deve_alterar_um_colaborador(self, connection, colaborador_default):
        repository = ColaboradorRepositoryDataBase(connection)
        repository.salvar(colaborador=colaborador_default, id_usuario=ID_USUARIO)
        cons_colaborador = repository.consultar_varios(cpf=colaborador_default.cpf)
        if cons_colaborador is None:
            assert False
        json = cons_colaborador[0].toJson()
        json["data_ini_ferias"] = "2024-04-10"
        json["data_fim_ferias"] = "2024-04-20"
        print(json)
        colaborador = Colaborador.fromJson(json)
        if colaborador is None:
            assert False
        output = repository.alterar(colaborador, ID_USUARIO)
        output2 = repository.consultar(colaborador.id)
        excluir(colaborador.nome, repository)
        assert output is True
        assert output2 is not None
        assert output2.id == colaborador.id
        assert output2.data_ini_ferias == colaborador.data_ini_ferias
        assert output2.data_fim_ferias == colaborador.data_fim_ferias

class TestExcluir:
    def test_deve_excluir_um_colaborador(self, connection, colaborador_default):
        repository = ColaboradorRepositoryDataBase(connection)
        repository.salvar(colaborador_default, ID_USUARIO)
        cons_colaborador = repository.consultar_varios(cpf=colaborador_default.cpf)
        if cons_colaborador is None:
            assert False
        colaborador = cons_colaborador[0]
        output = repository.excluir(colaborador.id)
        output2 = repository.consultar(colaborador.id)
        assert output is True
        assert output2 is None