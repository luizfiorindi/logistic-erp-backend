from src.domain.auth.auth_dto import AuthDTO


class AuthController:
    def __init__(self, auth_dto: AuthDTO) -> None:
        self.auth_dto = auth_dto

    def login(self, id_usuario: str, senha: str) -> bool | str:
        auth_login = self.auth_dto.valida_login(id_usuario, senha)
        if auth_login["cACESSO"] == "0" or auth_login["cEXPIRADO"] == "1":
            return auth_login["cMSG"]
        return True
    
    def alterar_senha(self, id_usuario: str, senha_atual: str, senha_nova: str) -> bool | str:
        return self.auth_dto.altera_senha(id_usuario, senha_atual, senha_nova)
    
    def usuario_acessos(self, id_usuario: str) -> dict | None:
        return self.auth_dto.get_usuario_acessos(id_usuario)