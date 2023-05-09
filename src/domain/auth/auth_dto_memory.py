from src.domain.auth.auth_dto import AuthDTO


class AuthDTOMemory(AuthDTO):
    def __init__(self, lista_logins: list[dict]) -> None:
        self.lista_logins = lista_logins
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