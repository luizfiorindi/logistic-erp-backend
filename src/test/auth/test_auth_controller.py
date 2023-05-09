from src.domain.auth.auth_controller import AuthController
from src.domain.auth.auth_dto_memory import AuthDTOMemory

lista_logins = [
    {"id_usuario": "teste.teste" , "senha": "@Autlog123", "cACESSO": "1", "cEXPIRADO": "0", "cMSG": "Usuário e Senha corretos."},
    {"id_usuario": "teste.teste2" , "senha": "@Autlog122", "cACESSO": "0", "cEXPIRADO": "0", "cMSG": "Usuário e/ou Senha inválido(s)."},
    {"id_usuario": "teste.teste3" , "senha": "@Autlog121", "cACESSO": "1", "cEXPIRADO": "1", "cMSG": "Senha expirada, favor efetuar a alteração."}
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
