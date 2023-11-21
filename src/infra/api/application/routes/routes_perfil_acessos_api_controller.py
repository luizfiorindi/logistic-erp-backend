from src.infra.api.application.controllers.perfil_acessos_api_controller import PerfilAcessosAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer


class RoutesPerfilAcessosAPIController:
    def __init__(
            self,
            httpserver: HttpServer,
            auth_middleware: AuthMiddleware,
            perfil_acessos_api_controller: PerfilAcessosAPIController
    ) -> None:
        self.http_server = httpserver
        self.auth_middleware = auth_middleware
        self.perfil_acessos_api_controller = perfil_acessos_api_controller
        self.salvar()
        self.consultar()
        self.consultar_varios()
        self.alterar()
    
    def salvar(self) -> None:
        callback = self.auth_middleware.valida_acesso
        self.http_server.on(
            "POST",
            "/perfil_acessos/salvar",
            lambda http_request: callback(http_request=http_request, callback=self.perfil_acessos_api_controller.salvar)
        )
    
    def consultar(self) -> None:
        callback = self.auth_middleware.valida_acesso
        self.http_server.on(
            "POST",
            "/perfil_acessos/consultar",
            lambda http_request: callback(http_request=http_request, callback=self.perfil_acessos_api_controller.consultar)
        )
    
    def consultar_varios(self) -> None:
        callback = self.auth_middleware.valida_acesso
        self.http_server.on(
            "POST",
            "/perfil_acessos/consultar_varios",
            lambda http_request: callback(http_request=http_request, callback=self.perfil_acessos_api_controller.consultar_varios)
        )

    def alterar(self) -> None:
        callback = self.auth_middleware.valida_acesso
        self.http_server.on(
            "POST",
            "/perfil_acessos/alterar",
            lambda http_request: callback(http_request=http_request, callback=self.perfil_acessos_api_controller.alterar)
        )