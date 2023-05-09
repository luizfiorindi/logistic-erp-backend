from src.domain.auth.auth_dto import AuthDTO


class AuthController:
    def __init__(self, auth_dto: AuthDTO) -> None:
        self.auth_dto = auth_dto

    def login(self, id_usuario: str, senha: str) -> bool | str:
        auth_login = self.auth_dto.valida_login(id_usuario, senha)
        if auth_login["cACESSO"] == "0" or auth_login["cEXPIRADO"] == "1":
            return auth_login["cMSG"]
        return True