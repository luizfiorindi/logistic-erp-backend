from src.infra.api.application.controllers.perfil_usuario_api_controller import PerfilUsuarioAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer


class RoutesPerfilUsuarioAPIController:
    def __init__(
            self, 
            httpserver: HttpServer, 
            auth_middleware: AuthMiddleware, 
            perfil_usuario_api_controller: PerfilUsuarioAPIController
    ) -> None:
        self.httpserver = httpserver
        self.auth_middleware = auth_middleware
        self.perfil_usuario_api_controller = perfil_usuario_api_controller
        self.adicionar()
        self.consultar()
        self.remover()

    def adicionar(self) -> None:
        callback = self.auth_middleware.valida_acesso
        self.httpserver.on(
            "POST", 
            "/perfil_usuario/adicionar",
            lambda http_request: callback(http_request=http_request, callback=self.perfil_usuario_api_controller.adicionar)
        )

    def consultar(self) -> None:
        callback = self.auth_middleware.valida_acesso
        self.httpserver.on(
            "POST",
            "/perfil_usuario/consultar",
            lambda http_request: callback(http_request=http_request, callback=self.perfil_usuario_api_controller.consultar)
        )
    
    def remover(self) -> None:
        callback = self.auth_middleware.valida_acesso
        self.httpserver.on(
            "POST",
            "/perfil_usuario/remover",
            lambda http_request: callback(http_request=http_request, callback=self.perfil_usuario_api_controller.remover)
        )