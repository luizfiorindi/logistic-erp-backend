from random import randint
from src.domain.auth.auth_dto import AuthDTO
from src.domain.auth.valida_senhas import ValidaSenha


class AuthDTOMemory(AuthDTO):
    def __init__(self, lista_logins: list[dict], usuarios_acessos: list[dict] = []) -> None:
        self.lista_logins = lista_logins
        self.usuarios_acessos = usuarios_acessos
        super().__init__()

    def valida_login(self, id_usuario: str, senha: str) -> dict:
        for login in self.lista_logins:
            if login["id_usuario"] == id_usuario and login["senha"] == senha:
                return {
                    "cACESSO": login["cACESSO"],
                    "cEXPIRADO": login["cEXPIRADO"],
                    "cMSG": login["cMSG"]
                }
        return {
            "cACESSO": "0",
            "cEXPIRADO": "0",
            "cMSG": "Usuário e/ou Senha inválido(s)."
        }

    def altera_senha(self, id_usuario: str, senha_atual: str, senha_nova: str) -> bool | str:
        login_data = {}
        for login in self.lista_logins:
            if login["id_usuario"] == id_usuario and login["senha"] == senha_atual:
                login_data = login
        if not login_data:
            return "Usuário e/ou Senha inválido(s)."
        if login_data["senha"] == senha_nova:
            return "Nova senha não pode ser igual a senha atual"
        if not ValidaSenha.validar(senha_nova):
            return "Nova senha não é uma senha válida"
        self.lista_logins.remove(login_data)
        login_data["senha"] = senha_nova
        self.lista_logins.append(login_data)
        return True

    def get_usuario_acessos(self, id_usuario: str) -> dict | None:
        for usuario_acessos in self.usuarios_acessos:
            if usuario_acessos["CODIGO_US"] == id_usuario:
                return usuario_acessos
        return None

    def gera_token_recupera_senha(self, id_usuario: str, ip: str) -> str | None:
        codigo_random = str(randint(1, 1000000))
        codigo_random = codigo_random.zfill(6)
        return codigo_random

    def valida_token_senha(self, id_usuario: str, token: str) -> bool:
        return True

    def altera_senha_token(self, id_usuario: str, nova_senha: str) -> bool | str:
        return False
