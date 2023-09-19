from src.domain.assets.envia_email import EnviaEmail
from src.domain.auth.auth_dto import AuthDTO
from src.domain.usuarios.usuarios_controller import UsuarioController
from src.infra.database.database_connection import Connection


class AuthController:
    def __init__(self, auth_dto: AuthDTO, usuario_controller: UsuarioController, connection: Connection) -> None:
        self.auth_dto = auth_dto
        self.usuario_controller = usuario_controller
        self.connection = connection

    def login(self, id_usuario: str, senha: str) -> bool | str:
        auth_login = self.auth_dto.valida_login(id_usuario, senha)
        if auth_login["cACESSO"] == "0" or auth_login["cEXPIRADO"] == "1":
            return auth_login["cMSG"]
        return True

    def alterar_senha(self, id_usuario: str, senha_atual: str, senha_nova: str) -> bool | str:
        return self.auth_dto.altera_senha(id_usuario, senha_atual, senha_nova)

    def usuario_acessos(self, id_usuario: str) -> dict | None:
        return self.auth_dto.get_usuario_acessos(id_usuario)

    def recuperar_senha(self, id_usuario: str, ip: str) -> bool | str:
        usuario = self.usuario_controller.consultar(id_usuario)
        if usuario is None or not usuario.ativo:
            return "Usuário inválido"

        token = self.auth_dto.gera_token_recupera_senha(id_usuario, ip)
        if isinstance(token, str):
            html = f'Seu token de recuperação de senha é: {token}'
            EnviaEmail(usuario.email,
                       None,
                       'Token de recuperação de Senha',
                       html,
                       self.connection).enviar_email()
            return True
        else:
            return False

    def validar_token_senha(self, id_usuario: str, token: str) -> bool:
        validado = self.auth_dto.valida_token_senha(id_usuario, token)
        return validado

    def alterar_senha_token(self, id_usuario: str, nova_senha: str) -> bool | str:
        return self.auth_dto.altera_senha_token(id_usuario, nova_senha)
