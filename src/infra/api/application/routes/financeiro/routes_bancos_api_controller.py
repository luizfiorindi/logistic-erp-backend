from src.infra.api.application.controllers.financeiro.bancos_api_controller import BancoApiController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer


class RoutesBancoAPIController:
    def __init__(self,
                  httpserver: HttpServer,
                  auth_middleware: AuthMiddleware,
                  banco_api_controller: BancoApiController
                ) -> None:
        self.__http_server = httpserver
        self.__auth_middleware = auth_middleware
        self.__banco_api_controller = banco_api_controller
        self.salvar()
        self.alterar()
        self.consultar()
        self.consultar_varios()

    def salvar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/banco/salvar",
            lambda http_request: callback(http_request=http_request, callback=self.__banco_api_controller.salvar)
        )
    
    def alterar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/banco/alterar",
            lambda http_request: callback(http_request=http_request, callback=self.__banco_api_controller.alterar)
        )

    def consultar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/banco/consultar",
            lambda http_request: callback(http_request=http_request, callback=self.__banco_api_controller.consultar)
        )

    def consultar_varios(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/banco/consultar_varios",
            lambda http_request: callback(http_request=http_request, callback=self.__banco_api_controller.consultar_varios)
        )