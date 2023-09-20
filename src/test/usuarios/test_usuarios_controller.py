from src.domain.usuarios.usuarios import Usuario
from src.domain.usuarios.usuarios_controller import UsuarioController
from src.domain.usuarios.usuario_dto_memory import UsuarioDTOMemory
from src.domain.usuarios.usuarios_dto_database import UsuarioDTODataBase
from src.infra.database.pyodbc_connection import PyodbcConnection
import pytest

lista_usuario: list = []
usuario_teste = Usuario("usuario.teste", "Usuario Teste", "usuario.teste@teste.com.br", "@Autlog123")
usuario_teste2 = Usuario("usuario.teste2", "Usuario Teste2", "usuario.teste2@teste.com.br", "@Autlog123")
usuario_teste3 = Usuario("usuario.teste3", "Usuario Teste3", "usuario.teste3@teste.com.br", "123456")
usuario_teste4 = Usuario("usuario.teste4", "Usuario Teste4", "usuario.teste4@teste.com.br", "123456")
usuario_teste123 = Usuario("usuario.teste2", "Usuario Teste2", "usuario.teste2@teste.com.br", "@Autlog123")


def test_deve_salvar_um_usuario():
    usuario_dto_memory = UsuarioDTOMemory(lista_usuario)
    usuario_controller = UsuarioController(usuario_dto_memory)
    assert usuario_controller.salvar(usuario_teste)


def test_deve_validar_os_dados_de_um_usuario():
    usuario_dto_memory = UsuarioDTOMemory(lista_usuario)
    usuario_controller = UsuarioController(usuario_dto_memory)
    assert usuario_controller.validar_dados(usuario_teste) is True


def test_nao_deve_criar_usuario_com_mesmo_id():
    usuario_dto_memory = UsuarioDTOMemory(lista_usuario)
    usuario_controller = UsuarioController(usuario_dto_memory)
    usuario_controller.salvar(usuario_teste)
    assert usuario_controller.salvar(usuario_teste) == "Usuário já existe"


def test_deve_salvar_um_novo_usuario():
    usuario_dto_memory = UsuarioDTOMemory(lista_usuario)
    usuario_controller = UsuarioController(usuario_dto_memory)
    usuario_controller.salvar(usuario_teste)
    assert usuario_controller.salvar(usuario_teste2) is True


def test_deve_consultar_um_usuario():
    usuario_dto_memory = UsuarioDTOMemory(lista_usuario)
    usuario_controller = UsuarioController(usuario_dto_memory)
    usuario_controller.salvar(usuario_teste)
    usuario = usuario_controller.consultar(usuario_teste.id)
    assert usuario.id == usuario_teste.id
    assert usuario.nome == usuario_teste.nome
    assert usuario.email == usuario_teste.email
    assert usuario.ativo == usuario_teste.ativo
    assert usuario.ponto_padrao == usuario_teste.ponto_padrao
    assert usuario.altera_senha == usuario_teste.altera_senha
    assert usuario.separador is False
    assert usuario.conferente is False
    assert usuario.data_altera_senha is None


def test_nao_deve_consultar_usuario_inexistente():
    usuario_dto_memory = UsuarioDTOMemory(lista_usuario)
    usuario_controller = UsuarioController(usuario_dto_memory)
    usuario_controller.salvar(usuario_teste)
    usuario_controller.salvar(usuario_teste2)
    usuario = usuario_controller.consultar(usuario_teste3)
    assert usuario is None


def test_deve_excluir_um_usuario():
    usuario_dto_memory = UsuarioDTOMemory(lista_usuario)
    usuario_controller = UsuarioController(usuario_dto_memory)
    usuario_controller.salvar(usuario_teste)
    usuario_controller.salvar(usuario_teste2)
    assert usuario_controller.excluir(usuario_teste2.id) is True
    assert usuario_controller.consultar(usuario_teste2.id) is None


def test_nao_deve_excluir_um_usuario_inexistente():
    usuario_dto_memory = UsuarioDTOMemory(lista_usuario)
    usuario_controller = UsuarioController(usuario_dto_memory)
    usuario_controller.salvar(usuario_teste)
    assert usuario_controller.excluir(usuario_teste2.id) == "Usuário não pode ser excluido ou inexistente"


def test_deve_alterar_os_dados_de_um_usuario():
    usuario_dto_memory = UsuarioDTOMemory(lista_usuario)
    usuario_controller = UsuarioController(usuario_dto_memory)
    usuario_controller.salvar(usuario_teste)
    usuario_teste.nome = "Usuario Teste1"
    usuario_teste.email = "usuario.teste1@teste.com.br"
    usuario_teste.altera_senha = False
    usuario_teste.ativo = False
    usuario_teste.ponto_padrao = 50
    assert usuario_controller.alterar(usuario_teste) is True
    usuario_alterado = usuario_controller.consultar(usuario_teste.id)
    assert usuario_teste.id == usuario_alterado.id
    assert usuario_teste.nome == usuario_alterado.nome
    assert usuario_teste.email == usuario_alterado.email
    assert usuario_teste.altera_senha == usuario_alterado.altera_senha
    assert usuario_teste.ativo == usuario_alterado.ativo
    assert usuario_teste.ponto_padrao == usuario_alterado.ponto_padrao


def test_nao_deve_alterar_um_usuario_inexistente():
    usuario_dto_memory = UsuarioDTOMemory(lista_usuario)
    usuario_controller = UsuarioController(usuario_dto_memory)
    assert usuario_controller.alterar(usuario_teste4) == "Usuário não encontrado"


# testes usando banco de dados
try:
    connection = PyodbcConnection()
    usuario_dto_database = UsuarioDTODataBase(connection)
    usuario_controller = UsuarioController(usuario_dto_database)
    is_connected = True
except Exception:
    is_connected = False


def test_deve_consultar_um_usuario_usando_banco_de_dados():
    if not is_connected:
        pytest.skip("Depende de conexão de rede e banco de dados")
    usuario_teste29 = Usuario("usuario.teste29", "Usuario Teste 29", "usuario.teste29@teste.com", "@Teste123")
    usuario_controller.salvar(usuario_teste29, "admin")
    usuario = usuario_controller.consultar("USUARIO.TESTE29")
    usuario_controller.excluir("USUARIO.TESTE29")
    assert usuario.id == "USUARIO.TESTE29"
    assert usuario.nome == "Usuario Teste 29"
    assert usuario.email == "usuario.teste29@teste.com"
    assert usuario.ativo is True
    assert usuario.ponto_padrao is None
    assert usuario.altera_senha is True
    assert usuario.separador is False
    assert usuario.conferente is False


def test_deve_salvar_um_usuario_usando_banco_de_dados():
    if not is_connected:
        pytest.skip("Depende de conexão de rede e banco de dados")
    usuario_teste29 = Usuario("USUARIO_TESTE29", "Usuario Teste 29", "usuario.teste29@teste.com", "@Teste123")
    retorno = usuario_controller.salvar(usuario_teste29)
    usuario_controller.excluir("USUARIO_TESTE29")
    assert retorno is True


def test_deve_alterar_um_usuario_usando_banco_de_dados():
    if not is_connected:
        pytest.skip("Depende de conexão de rede e banco de dados")
    usuario_teste29 = Usuario("USUARIO_TESTE29", "Usuario Teste 29", "usuario.teste29@teste.com", "@Teste123")
    usuario_controller.salvar(usuario_teste29)
    usuario = usuario_controller.consultar("USUARIO_TESTE29")
    usuario.nome = "Usuario Teste0"
    usuario.email = "usuario.teste0@teste.com.br"
    usuario.ativo = False
    usuario.ponto_padrao = 2
    usuario.separador = True
    usuario.conferente = True
    usuario.altera_senha = False
    retorno = usuario_controller.alterar(usuario, "admin")
    usuario_controller.excluir("USUARIO_TESTE29")
    assert retorno is True


def test_deve_alterar_a_senha_de_um_usuario_usando_banco_de_dados():
    if not is_connected:
        pytest.skip("Depende de conexão de rede e banco de dados")
    usuario_teste29 = Usuario("USUARIO_TESTE29", "Usuario Teste 29", "usuario.teste29@teste.com", "@Teste123")
    usuario_controller.salvar(usuario_teste29)
    retorno = usuario_controller.altera_senha("USUARIO_TESTE29", "@Autlog123")
    usuario_controller.excluir("USUARIO_TESTE29")
    assert retorno is True


def test_deve_excluir_um_usuario_usando_banco_de_dados():
    if not is_connected:
        pytest.skip("Depende de conexão de rede e banco de dados")
    usuario_teste29 = Usuario("USUARIO_TESTE29", "Usuario Teste 29", "usuario.teste29@teste.com", "@Teste123")
    usuario_controller.salvar(usuario_teste29)
    assert usuario_controller.excluir("USUARIO_TESTE29") is True


def test_deve_consultar_um_lista_de_usuarios():
    if not is_connected:
        pytest.skip("Depende de conexão de rede e banco de dados")
    usuarios = usuario_controller.consultar_usuarios()
    assert usuarios is not None
