from src.infra.api.application.controllers.financeiro.centro_custo_api_controller import CentroCustoAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer


class RoutesCentroCustoAPIController:
    def __init__(self,
                 http_server:HttpServer,
                 auth_middleware: AuthMiddleware,
                 cc_api_controller: CentroCustoAPIController
                ) -> None:
        self.__http_server = http_server
        self.__auth_middleware = auth_middleware
        self.__cc_api_controller = cc_api_controller
        self.salvar()
        self.consultar_varios()
        self.alterar()
        self.consultar()


    def salvar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/centro_custo/salvar",
            lambda http_request: callback(http_request=http_request, callback=self.__cc_api_controller.salvar)
        )

    def consultar_varios(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/centro_custo/consultar_varios",
            lambda http_request: callback(http_request=http_request, callback=self.__cc_api_controller.consultar_varios)
        )

    def alterar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/centro_custo/alterar",
            lambda http_request: callback(http_request=http_request, callback=self.__cc_api_controller.alterar)
        )

    def consultar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/centro_custo/consultar",
            lambda http_request: callback(http_request=http_request, callback=self.__cc_api_controller.consultar)
        )
