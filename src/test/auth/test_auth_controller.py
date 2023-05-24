from src.domain.auth.auth_controller import AuthController
from src.domain.auth.auth_dto_memory import AuthDTOMemory
from src.domain.auth.auth_dto_database import AuthDTODataBase
from src.infra.database.pyodbc_connection import PyodbcConnection
import pytest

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
    

def test_deve_fazer_um_login():
    auth_dto_memory = AuthDTOMemory(lista_logins)
    auth_controller = AuthController(auth_dto_memory)
    assert auth_controller.login("teste.teste", "@Autlog123") == True

def test_nao_deve_fazer_um_login_sem_acesso():
    auth_dto_memory = AuthDTOMemory(lista_logins)
    auth_controller = AuthController(auth_dto_memory)
    assert auth_controller.login("teste.teste2", "@Autlog122") == "Usuário e/ou Senha inválido(s)."

def test_nao_deve_fazer_um_login_com_senha_expirada():
    auth_dto_memory = AuthDTOMemory(lista_logins)
    auth_controller = AuthController(auth_dto_memory)
    assert auth_controller.login("teste.teste3", "@Autlog121") == "Senha expirada, favor efetuar a alteração."

def test_deve_alterar_a_senha_de_um_login_valido():
    auth_dto_memory = AuthDTOMemory(lista_logins)
    auth_controller= AuthController(auth_dto_memory)
    assert auth_controller.alterar_senha("teste.teste4", "@Autlog120" , "@Autlog124") == True

def test_nao_deve_alterar_a_senha_de_um_login_invalido():
    auth_dto_memory = AuthDTOMemory(lista_logins)
    auth_controller= AuthController(auth_dto_memory)
    assert auth_controller.alterar_senha("usuario.invalido", "@Autlog100", "@Autlog101") == "Usuário e/ou Senha inválido(s)."

def test_nao_deve_alterar_uma_senha_repetida():
    auth_dto_memory = AuthDTOMemory(lista_logins)
    auth_controller= AuthController(auth_dto_memory)
    assert auth_controller.alterar_senha("teste.teste3", "@Autlog121" , "@Autlog121") == "Nova senha não pode ser igual a senha atual"

def test_nao_deve_alterar_uma_senha_com_nova_senha_invalida():
    auth_dto_memory = AuthDTOMemory(lista_logins)
    auth_controller= AuthController(auth_dto_memory)
    assert auth_controller.alterar_senha("teste.teste3", "@Autlog121" , "Autlog121") == "Nova senha não é uma senha válida"

def test_deve_consultar_os_acessos_de_um_usuario():
    auth_dto_memory = AuthDTOMemory(lista_logins, usuarios_acessos)
    auth_controller= AuthController(auth_dto_memory)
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
    auth_controller= AuthController(auth_dto_memory)
    acessos = auth_controller.usuario_acessos("teste.teste3")
    assert acessos is None
    
# testes com banco de dados
@pytest.mark.skip(reason="Depende de conexão de rede e banco")
def test_deve_fazer_um_login_usando_banco_de_dados():
    connection = PyodbcConnection()
    auth_dto_data_base = AuthDTODataBase(connection)
    auth_controller = AuthController(auth_dto_data_base)
    assert auth_controller.login("teste.ti", "@Autlog124") == True

@pytest.mark.skip(reason="Depende de conexão de rede e banco")
def test_nao_deve_fazer_um_login_sem_acesso_usando_banco_de_dados():
    connection = PyodbcConnection()
    auth_dto_data_base = AuthDTODataBase(connection)
    auth_controller = AuthController(auth_dto_data_base)
    assert auth_controller.login("sistema", "") == "Usuário e/ou Senha inválido(s)."

@pytest.mark.skip(reason="Depende de conexão de rede e banco")
def test_deve_alterar_a_senha_de_um_login_valido_usando_banco_de_dados():
    connection = PyodbcConnection()
    auth_dto_data_base = AuthDTODataBase(connection)
    auth_controller = AuthController(auth_dto_data_base)
    assert auth_controller.alterar_senha("teste.ti", "@Autlog123" , "@Autlog124") == True

@pytest.mark.skip(reason="Depende de conexão de rede e banco")
def test_deve_consultar_os_acessos_de_um_usuario_usando_banco_de_dados():
    connection = PyodbcConnection()
    auth_dto_data_base = AuthDTODataBase(connection)
    auth_controller= AuthController(auth_dto_data_base)
    acessos = auth_controller.usuario_acessos("USUARIO.TESTE")
    assert acessos is not None
    assert acessos["CODIGO_US"] == "USUARIO.TESTE"
    assert acessos["cCADASTRO_TRANSP_PA"] == "1"
    assert acessos["cTRANSPORTE_PA"] == "0"
   
@pytest.mark.skip(reason="Depende de conexão de rede e banco")
def test_nao_deve_consultar_os_acessos_de_um_usuario_sem_acessos_usando_banco_de_dados():
    connection = PyodbcConnection()
    auth_dto_data_base = AuthDTODataBase(connection)
    auth_controller= AuthController(auth_dto_data_base)
    acessos = auth_controller.usuario_acessos("teste.teste")
    assert acessos is None