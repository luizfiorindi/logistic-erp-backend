import pytest
from src.domain.usuarios.perfil_usuarios_controller import \
    PerfilUsuarioController
from src.domain.usuarios.perfil_usuarios_dto_data_base import \
    PerfilUsuarioDTODataBase
from src.domain.usuarios.perfil_usuarios_dto_memory import \
    PerfilUsuarioDTOMemory
from src.domain.usuarios.usuarios import Usuario
from src.domain.usuarios.usuarios_controller import UsuarioController
from src.domain.usuarios.usuarios_dto_database import UsuarioDTODataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


def test_deve_adicionar_um_perfil_para_um_usuario():
    perfil_usuario_dto_memory1 = PerfilUsuarioDTOMemory()
    perfil_usuario_controller1 = PerfilUsuarioController(perfil_usuario_dto_memory1)
    assert perfil_usuario_controller1.adicionar("teste_usuario", 1) is True


def test_nao_deve_adicionar_um_perfil_duplicado_para_um_usuario():
    perfil_usuario_dto_memory2 = PerfilUsuarioDTOMemory()
    perfil_usuario_controller2 = PerfilUsuarioController(perfil_usuario_dto_memory2)
    perfil_usuario_controller2.adicionar("teste_usuario", 1)
    assert perfil_usuario_controller2.adicionar("teste_usuario", 1) == "Perfil já adicionado para esse usuário"


def test_deve_consultar_um_perfil_de_um_usuario():
    perfil_usuario_dto_memory3 = PerfilUsuarioDTOMemory()
    perfil_usuario_controller3 = PerfilUsuarioController(perfil_usuario_dto_memory3)
    perfil_usuario_controller3.adicionar("teste_usuario", 1)
    perfil_usuario = perfil_usuario_controller3.consultar("teste_usuario")
    assert perfil_usuario[0]["id_perfil"] == 1
    assert perfil_usuario[0]["id_usuario"] == "teste_usuario"


def test_nao_deve_consultar_um_perfil_inexistente_de_um_usuario():
    perfil_usuario_dto_memory4 = PerfilUsuarioDTOMemory()
    perfil_usuario_controller4 = PerfilUsuarioController(perfil_usuario_dto_memory4)
    perfil_usuario_controller4.adicionar("teste_usuario", 1)
    assert perfil_usuario_controller4.consultar("teste_usuario2") is None


def test_deve_consultar_mais_de_um_perfil_de_um_usuario():
    perfil_usuario_dto_memory5 = PerfilUsuarioDTOMemory()
    perfil_usuario_controller5 = PerfilUsuarioController(perfil_usuario_dto_memory5)
    perfil_usuario_controller5.adicionar("teste_usuario", 1)
    perfil_usuario_controller5.adicionar("teste_usuario", 2)
    perfil_usuario = perfil_usuario_controller5.consultar("teste_usuario")
    assert perfil_usuario[0]["id_perfil"] == 1
    assert perfil_usuario[1]["id_perfil"] == 2


def test_nao_deve_consultar_perfil_de_outros_usuarios():
    perfil_usuario_dto_memory6 = PerfilUsuarioDTOMemory()
    perfil_usuario_controller6 = PerfilUsuarioController(perfil_usuario_dto_memory6)
    perfil_usuario_controller6.adicionar("teste_usuario", 1)
    perfil_usuario_controller6.adicionar("teste_usuario", 2)
    perfil_usuario_controller6.adicionar("teste_usuario2", 1)
    perfil_usuario_controller6.adicionar("teste_usuario2", 2)
    perfil_usuario = perfil_usuario_controller6.consultar("teste_usuario")
    for perfil in perfil_usuario:
        assert perfil["id_usuario"] == "teste_usuario"


def test_deve_remover_um_perfil_de_um_usuario():
    perfil_usuario_dto_memory7 = PerfilUsuarioDTOMemory()
    perfil_usuario_controller7 = PerfilUsuarioController(perfil_usuario_dto_memory7)
    perfil_usuario_controller7.adicionar("teste_usuario", 1)
    perfil_usuario_controller7.adicionar("teste_usuario", 2)
    assert perfil_usuario_controller7.remover("teste_usuario", 2) is True
    perfil_usuario = perfil_usuario_controller7.consultar("teste_usuario")
    for perfil in perfil_usuario:
        assert perfil["id_perfil"] == 1


def test_nao_deve_remover_um_perfil_inexistente_de_um_usuario():
    perfil_usuario_dto_memory8 = PerfilUsuarioDTOMemory()
    perfil_usuario_controller8 = PerfilUsuarioController(perfil_usuario_dto_memory8)
    perfil_usuario_controller8.adicionar("teste_usuario", 1)
    perfil_usuario_controller8.adicionar("teste_usuario", 2)
    assert perfil_usuario_controller8.remover("teste_usuario", 3) == "Perfil não encontrado para esse usuário"
    assert perfil_usuario_controller8.remover("teste_usuario22", 1) == "Perfil não encontrado para esse usuário"


# usando bando de dados
try:
    connection = PyodbcConnection()
    perfil_usuario_dto_data_base = PerfilUsuarioDTODataBase(connection)
    perfil_usuario_controller = PerfilUsuarioController(perfil_usuario_dto_data_base)
    usuario_dto_database = UsuarioDTODataBase(connection)
    usuario_controller = UsuarioController(usuario_dto_database)
    is_connected = True
except Exception:
    is_connected = False


def test_deve_adicionar_um_perfil_para_um_usuario_usando_banco_de_dados():
    if not is_connected:
        pytest.skip("Depende de rede e banco de dados")
    usuario_teste29 = Usuario("USUARIO_TESTE29", "Usuario Teste 29", "usuario.teste29@teste.com", "@Teste123")
    usuario_controller.salvar(usuario_teste29, "admin")
    retorno = perfil_usuario_controller.adicionar("USUARIO_TESTE29", 22)
    perfil_usuario_controller.remover("USUARIO_TESTE29", 22)
    usuario_controller.excluir("USUARIO_TESTE29")
    assert retorno is True


def test_deve_consultar_um_perfil_de_um_usuario_usando_banco_dados():
    if not is_connected:
        pytest.skip("Depende de rede e banco de dados")
    usuario_teste29 = Usuario("USUARIO_TESTE29", "Usuario Teste 29", "usuario.teste29@teste.com", "@Teste123")
    usuario_controller.salvar(usuario_teste29, "admin")
    perfil_usuario_controller.adicionar("USUARIO_TESTE29", 22)
    perfil_usuario = perfil_usuario_controller.consultar("USUARIO_TESTE29")
    perfil_usuario_controller.remover("USUARIO_TESTE29", 22)
    usuario_controller.excluir("USUARIO_TESTE29")
    assert perfil_usuario is not None
    assert perfil_usuario[0]["id_usuario"] == "USUARIO_TESTE29"


def test_deve_remover_um_perfil_de_um_usuario_usando_banco_de_dados():
    if not is_connected:
        pytest.skip("Depende de rede e banco de dados")
    usuario_teste29 = Usuario("USUARIO_TESTE29", "Usuario Teste 29", "usuario.teste29@teste.com", "@Teste123")
    usuario_controller.salvar(usuario_teste29, "admin")
    perfil_usuario_controller.adicionar("USUARIO_TESTE29", 22)
    retorno = perfil_usuario_controller.remover("USUARIO_TESTE29", 22)
    usuario_controller.excluir("USUARIO_TESTE29")
    assert retorno is True
