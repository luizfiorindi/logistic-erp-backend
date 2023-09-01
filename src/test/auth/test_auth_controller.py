import pytest
from src.domain.auth.auth_controller import AuthController
from src.domain.auth.auth_dto_database import AuthDTODataBase
from src.domain.auth.auth_dto_memory import AuthDTOMemory
from src.domain.usuarios.acessos import create_acessos
from src.domain.usuarios.perfil_acessos import PerfilAcesso
from src.domain.usuarios.perfil_acessos_controller import PerfilAcessoController
from src.domain.usuarios.perfil_acessos_dto_database import PerfilAcessoDTODataBase
from src.domain.usuarios.usuarios import Usuario
from src.domain.usuarios.usuarios_controller import UsuarioController
from src.domain.usuarios.usuarios_dto_database import UsuarioDTODataBase
from src.infra.database.database_connection import Connection
from src.infra.database.pyodbc_connection import PyodbcConnection

lista_logins = [
    {"id_usuario": "teste.teste" , "senha": "@Autlog123", "cACESSO": "1", "cEXPIRADO": "0", "cMSG": "Usuário e Senha corretos."},
    {"id_usuario": "teste.teste2" , "senha": "@Autlog122", "cACESSO": "0", "cEXPIRADO": "0", "cMSG": "Usuário e/ou Senha inválido(s)."},
    {"id_usuario": "teste.teste3" , "senha": "@Autlog121", "cACESSO": "1", "cEXPIRADO": "1", "cMSG": "Senha expirada, favor efetuar a alteração."},
    {"id_usuario": "teste.teste4" , "senha": "@Autlog120", "cACESSO": "1", "cEXPIRADO": "1", "cMSG": "Senha expirada, favor efetuar a alteração."}
]

usuarios_acessos = [
    {"CODIGO_US": "teste.teste", "cMENU_TI_PA": "1", "cTI_PA": "1"},
    {"CODIGO_US": "teste.teste2", "cMENU_TI_PA": "0", "cTI_PA": "0"},
] 

class MockConnection(Connection):
    def query(self, statement: str, params: list):
        return True
    
    def execute(self, statement: str, params: list) -> bool:
        return True
    
    def close(self) -> None:
        return None
    
mock_connetion = MockConnection()
usuario_dto_database = UsuarioDTODataBase(mock_connetion)
mock_usuario_controller = UsuarioController(usuario_dto_database)

def test_deve_fazer_um_login():
    auth_dto_memory = AuthDTOMemory(lista_logins)
    auth_controller = AuthController(auth_dto_memory, mock_usuario_controller, mock_connetion)
    assert auth_controller.login("teste.teste", "@Autlog123") == True

def test_nao_deve_fazer_um_login_sem_acesso():
    auth_dto_memory = AuthDTOMemory(lista_logins)
    auth_controller = AuthController(auth_dto_memory, mock_usuario_controller, mock_connetion)
    assert auth_controller.login("teste.teste2", "@Autlog122") == "Usuário e/ou Senha inválido(s)."

def test_nao_deve_fazer_um_login_com_senha_expirada():
    auth_dto_memory = AuthDTOMemory(lista_logins)
    auth_controller = AuthController(auth_dto_memory, mock_usuario_controller, mock_connetion)
    assert auth_controller.login("teste.teste3", "@Autlog121") == "Senha expirada, favor efetuar a alteração."

def test_deve_alterar_a_senha_de_um_login_valido():
    auth_dto_memory = AuthDTOMemory(lista_logins)
    auth_controller= AuthController(auth_dto_memory, mock_usuario_controller, mock_connetion)
    assert auth_controller.alterar_senha("teste.teste4", "@Autlog120" , "@Autlog124") == True

def test_nao_deve_alterar_a_senha_de_um_login_invalido():
    auth_dto_memory = AuthDTOMemory(lista_logins)
    auth_controller= AuthController(auth_dto_memory, mock_usuario_controller, mock_connetion)
    assert auth_controller.alterar_senha("usuario.invalido", "@Autlog100", "@Autlog101") == "Usuário e/ou Senha inválido(s)."

def test_nao_deve_alterar_uma_senha_repetida():
    auth_dto_memory = AuthDTOMemory(lista_logins)
    auth_controller= AuthController(auth_dto_memory, mock_usuario_controller, mock_connetion)
    assert auth_controller.alterar_senha("teste.teste3", "@Autlog121" , "@Autlog121") == "Nova senha não pode ser igual a senha atual"

def test_nao_deve_alterar_uma_senha_com_nova_senha_invalida():
    auth_dto_memory = AuthDTOMemory(lista_logins)
    auth_controller= AuthController(auth_dto_memory, mock_usuario_controller, mock_connetion)
    assert auth_controller.alterar_senha("teste.teste3", "@Autlog121" , "Autlog121") == "Nova senha não é uma senha válida"

def test_deve_consultar_os_acessos_de_um_usuario():
    auth_dto_memory = AuthDTOMemory(lista_logins, usuarios_acessos)
    auth_controller= AuthController(auth_dto_memory, mock_usuario_controller, mock_connetion)
    acessos = auth_controller.usuario_acessos("teste.teste")
    acessos2 = auth_controller.usuario_acessos("teste.teste2")
    assert acessos is not None
    assert acessos["CODIGO_US"] == "teste.teste"
    assert acessos["cMENU_TI_PA"] == "1"
    assert acessos["cTI_PA"] == "1"
    assert acessos2 is not None
    assert acessos2["CODIGO_US"] == "teste.teste2"
    assert acessos2["cMENU_TI_PA"] == "0"
    assert acessos2["cTI_PA"] == "0"

def test_nao_deve_consultar_os_acessos_de_um_usuario_sem_acessos():
    auth_dto_memory = AuthDTOMemory(lista_logins, usuarios_acessos)
    auth_controller= AuthController(auth_dto_memory, mock_usuario_controller, mock_connetion)
    acessos = auth_controller.usuario_acessos("teste.teste3")
    assert acessos is None
    
# testes com banco de dados
try:
    connection = PyodbcConnection()
    auth_dto_data_base = AuthDTODataBase(connection)
    usuario_dto_database = UsuarioDTODataBase(connection)
    usuario_controller = UsuarioController(usuario_dto_database)
    auth_controller = AuthController(auth_dto_data_base, usuario_controller, connection)
    perfil_acesso_dto_database = PerfilAcessoDTODataBase(connection)
    perfil_acesso_controller = PerfilAcessoController(perfil_acesso_dto_database)
    isconnected = True
except:
    isconnected = False

def test_deve_fazer_um_login_usando_banco_de_dados():
    if not isconnected:
        pytest.skip("Depende de conexão de rede e banco")
    usuario_teste29 = Usuario("USUARIO_TESTE29", "Usuario Teste 29", "usuario.teste29@teste.com", "@Teste123", False)
    usuario_controller.salvar(usuario_teste29)
    retorno = auth_controller.login("USUARIO_TESTE29", "@Teste123")
    usuario_controller.excluir("USUARIO_TESTE29")
    assert retorno == True

def test_nao_deve_fazer_um_login_sem_acesso_usando_banco_de_dados():
    if not isconnected:
        pytest.skip("Depende de conexão de rede e banco")
    assert auth_controller.login("USUARIO_TESTE29", "@Teste123") == "Usuário e/ou Senha inválido(s)."

def test_deve_alterar_a_senha_de_um_login_valido_usando_banco_de_dados():
    if not isconnected:
        pytest.skip("Depende de conexão de rede e banco")
    usuario_teste29 = Usuario("USUARIO_TESTE29", "Usuario Teste 29", "usuario.teste29@teste.com", "@Teste123")
    usuario_controller.salvar(usuario_teste29)
    retorno = auth_controller.alterar_senha("USUARIO_TESTE29", "@Teste123" , "@Teste124") == True
    usuario_controller.excluir("USUARIO_TESTE29")
    assert retorno == True

def test_deve_gerar_um_token_para_recuperar_senha():
    if not isconnected:
        pytest.skip("Depende de conexão de rede e banco")
    resposta = auth_controller.recuperar_senha('SISTEMA','192.168.0.69')
    assert resposta == True

def test_nao_deve_gerar_um_token_para_usuario_invalido():
    if not isconnected:
        pytest.skip("Depende de conexão de rede e banco")
    resposta = auth_controller.recuperar_senha('ZEQUINHA','192.168.0.69')
    assert isinstance(resposta, str)

def test_deve_retornar_token_valido():
    if not isconnected:
        pytest.skip("Depende de conexão de rede e banco") 
    token = auth_dto_data_base.gera_token_recupera_senha('SISTEMA', '192.168.0.0')
    resposta = auth_controller.validar_token_senha('SISTEMA',token)
    assert resposta == True

def test_deve_retornar_usuario_token_invalido():
    if not isconnected:
        pytest.skip("Depende de conexão de rede e banco") 
    token = auth_dto_data_base.gera_token_recupera_senha('SISTEMA', '192.168.0.0')
    resposta = auth_controller.validar_token_senha('LUIZ.FIORINDI',token)
    assert resposta == False

def test_deve_retornar_token_invalido():
    if not isconnected:
        pytest.skip("Depende de conexão de rede e banco") 
    resposta = auth_controller.validar_token_senha('SISTEMA','123456')
    assert resposta == False

