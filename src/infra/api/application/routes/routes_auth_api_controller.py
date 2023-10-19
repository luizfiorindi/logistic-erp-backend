from src.infra.api.application.controllers.auth_api_controller import AuthAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer


class RoutesAuthAPIController:
    def __init__(
                self,
                httpserver: HttpServer,
                auth_api_controller: AuthAPIController,
                auth_middleware: AuthMiddleware,
    ) -> None:
        self.http_server = httpserver
        self.auth_api_controller = auth_api_controller
        self.auth_middleware = auth_middleware
        self.auth_login()
        self.auth_atualiza_access_token()
        self.auth_altera_senha()
        self.auth_usuario_acessos()
        self.auth_recupera_senha_token()
        self.auth_valida_token_senha()
        self.auth_altera_senha_token()

    def auth_login(self) -> None:
        self.http_server.on("POST", "/login", self.auth_api_controller.login)

    def auth_atualiza_access_token(self) -> None:
        self.http_server.on("POST", "/refresh_access", self.auth_api_controller.atualiza_token)

    def auth_altera_senha(self) -> None:
        self.http_server.on("POST", "/altera_senha", self.auth_api_controller.alterar_senha)

    def auth_usuario_acessos(self) -> None:
        callback = self.auth_middleware.valida_acesso
        self.http_server.on(
           "POST",
           "/usuario_acessos",
           lambda http_request: callback(http_request=http_request, callback=self.auth_api_controller.usuario_acessos)
        )

    def auth_recupera_senha_token(self) -> None:
        self.http_server.on("POST", "/recupera_senha_token", self.auth_api_controller.recupera_senha_token)

    def auth_valida_token_senha(self) -> None:
        self.http_server.on("POST", "/valida_token_senha", self.auth_api_controller.valida_token_senha)

    def auth_altera_senha_token(self) -> None:
        self.http_server.on("POST", "/altera_senha_token", self.auth_api_controller.altera_senha_token)
