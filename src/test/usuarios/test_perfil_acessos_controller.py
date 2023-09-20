from src.domain.usuarios.perfil_acessos import PerfilAcesso
from src.domain.usuarios.perfil_acessos_controller import PerfilAcessoController
from src.domain.usuarios.perfil_acessos_dto_memory import PerfilAcessoDTOMemory
from src.domain.usuarios.perfil_acessos_dto_database import PerfilAcessoDTODataBase
from src.infra.database.pyodbc_connection import PyodbcConnection
from src.domain.usuarios.acessos import create_acessos
import pytest

acessos = {
    "cMENU_RECEBIMENTO_PA": True,
    "cMENU_CADASTRO_PA": True,
    "cMENU_FERRAMENTAS_PA": True,
    "cMENU_INVENTARIO_PA": True,
    "cMENU_EXPEDICAO_PA": True,
    "cMENU_OS_PA": True,
    "cTI_PA": True
}


def test_deve_salvar_um_novo_perfil():
    perfil_teste = PerfilAcesso("Perfil Teste", acessos)
    perfil_acesso_dto_memory = PerfilAcessoDTOMemory([])
    perfil_acesso_controller = PerfilAcessoController(perfil_acesso_dto_memory)
    assert perfil_acesso_controller.salvar(perfil_teste) is True


def test_deve_consultar_um_perfil():
    perfil_teste = PerfilAcesso("Perfil Teste", acessos, 1)
    perfil_acesso_dto_memory = PerfilAcessoDTOMemory([])
    perfil_acesso_controller = PerfilAcessoController(perfil_acesso_dto_memory)
    perfil_acesso_controller.salvar(perfil_teste) is True
    perfil_consulta = perfil_acesso_controller.consultar(1)
    assert perfil_consulta is not None
    assert perfil_consulta.nome == "PERFIL TESTE"


def test_deve_consultar_mais_de_um_perfil():
    perfil_teste = PerfilAcesso("Perfil Teste", acessos, 1)
    perfil_teste2 = PerfilAcesso("Perfil Teste2", acessos, 2)
    perfil_teste3 = PerfilAcesso("Perfil Teste3", acessos, 3)
    perfil_acesso_dto_memory = PerfilAcessoDTOMemory([perfil_teste, perfil_teste2])
    perfil_acesso_controller = PerfilAcessoController(perfil_acesso_dto_memory)
    lista_perfil = perfil_acesso_controller.consultar_todos()
    assert lista_perfil is not None
    assert lista_perfil.count(perfil_teste) == 1
    assert lista_perfil.count(perfil_teste2) == 1
    assert lista_perfil.count(perfil_teste3) == 0


def test_nao_deve_consultar_mais_de_um_pefil():
    perfil_acesso_dto_memory = PerfilAcessoDTOMemory([])
    perfil_acesso_controller = PerfilAcessoController(perfil_acesso_dto_memory)
    assert perfil_acesso_controller.consultar_todos() is None


def test_deve_alterar_um_perfil():
    perfil_teste = PerfilAcesso("Perfil Teste", acessos, 1)
    perfil_teste2 = PerfilAcesso("Perfil Teste2", acessos, 2)
    perfil_teste3 = PerfilAcesso("Perfil Teste3", acessos, 3)
    perfil_acesso_dto_memory = PerfilAcessoDTOMemory([perfil_teste, perfil_teste2, perfil_teste3])
    perfil_acesso_controller = PerfilAcessoController(perfil_acesso_dto_memory)
    perfil_teste2.nome = "Perfil Teste2Alterado"
    perfil_teste2.ativo = False
    perfil_teste2.acessos["cMENU_RECEBIMENTO_PA"] = False
    assert perfil_acesso_controller.alterar(perfil_teste2) is True
    perfil_alterado = perfil_acesso_controller.consultar(2)
    assert perfil_alterado.nome == "PERFIL TESTE2ALTERADO"
    assert perfil_alterado.ativo is False
    assert perfil_alterado.acessos["cMENU_RECEBIMENTO_PA"] is False


def test_nao_deve_alterar_um_perfil_inexistente():
    perfil_teste = PerfilAcesso("Perfil Teste", acessos, 1)
    perfil_teste2 = PerfilAcesso("Perfil Teste2", acessos, 2)
    perfil_teste3 = PerfilAcesso("Perfil Teste3", acessos, 3)
    perfil_acesso_dto_memory = PerfilAcessoDTOMemory([perfil_teste, perfil_teste2])
    perfil_acesso_controller = PerfilAcessoController(perfil_acesso_dto_memory)
    assert perfil_acesso_controller.alterar(perfil_teste3) == "Perfil não econtrado"


# usando banco de dados
try:
    connection = PyodbcConnection()
    perfil_acesso_dto_database = PerfilAcessoDTODataBase(connection)
    perfil_acesso_controller = PerfilAcessoController(perfil_acesso_dto_database)
    is_connected = True
except Exception:
    is_connected = False


def test_deve_consultar_mais_de_um_perfil_usando_banco_de_dados():
    if not is_connected:
        pytest.skip("Depende de rede e banco de dados")
    lista_perfil = perfil_acesso_controller.consultar_todos()
    assert lista_perfil is not None


def test_deve_consultar_um_perfil_usando_banco_de_dados():
    if not is_connected:
        pytest.skip("Depende de rede e banco de dados")
    acessos_teste = create_acessos()
    acessos_teste["cMENU_TI_PA"] = "1"
    acessos_teste["cTI_PA"] = "1"
    perfil_teste = PerfilAcesso("PERFIL TESTE", acessos_teste)
    perfil_acesso_controller.salvar(perfil_teste, "SISTEMA")
    lista_perfil = perfil_acesso_controller.consultar_todos()
    for perfil in lista_perfil:
        if perfil.nome == "PERFIL TESTE":
            id_perfil = perfil.id
    perfil_consulta = perfil_acesso_controller.consultar(id_perfil)
    connection.execute("delete from TB_PERFIL_ACESSO where iCODIGO_PA = ?", [id_perfil])
    assert perfil_consulta is not None
    assert perfil_consulta.nome == "PERFIL TESTE"
    assert perfil_consulta.acessos.get("cMENU_TI_PA") == "1"


def test_deve_salvar_um_perfil_usando_banco_de_dados():
    if not is_connected:
        pytest.skip("Depende de rede e banco de dados")
    acessos_teste = create_acessos()
    acessos_teste["cMENU_TI_PA"] = "1"
    acessos_teste["cTI_PA"] = "1"
    perfil_teste = PerfilAcesso("perfil teste", acessos_teste)
    retorno = perfil_acesso_controller.salvar(perfil_teste, "SISTEMA") is True
    connection.execute("delete from TB_PERFIL_ACESSO where cnome_pa = ?", [perfil_teste.nome])
    assert retorno is True


def test_deve_alterar_um_perfil_usando_banco_de_dados():
    if not is_connected:
        pytest.skip("Depende de rede e banco de dados")
    acessos_teste = create_acessos()
    acessos_teste["cMENU_TI_PA"] = "1"
    acessos_teste["cTI_PA"] = "1"
    perfil_teste = PerfilAcesso("PERFIL TESTE", acessos_teste)
    perfil_acesso_controller.salvar(perfil_teste, "SISTEMA")
    lista_perfil = perfil_acesso_controller.consultar_todos()
    for perfil in lista_perfil:
        if perfil.nome == "PERFIL TESTE":
            id_perfil = perfil.id
    perfil_teste = perfil_acesso_controller.consultar(id_perfil)
    assert perfil_teste is not None
    perfil_teste.ativo = False
    perfil_teste.acessos["cMENU_TI_PA"] = "0"
    perfil_teste.acessos["cTI_PA"] = "0"
    perfil_teste.nome = "perfil teste inativo"
    retorno = perfil_acesso_controller.alterar(perfil_teste, "sistema") is True
    connection.execute("delete from TB_PERFIL_ACESSO where iCODIGO_PA = ?", [id_perfil])
    assert retorno is True
