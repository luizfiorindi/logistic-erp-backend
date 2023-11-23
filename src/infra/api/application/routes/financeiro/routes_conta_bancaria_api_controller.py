from src.infra.api.application.controllers.financeiro.contas_bancaria_api_controller import ContaBancariaAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer


class RoutesContaBancariaAPIController:
    def __init__(self,
                 httpserver: HttpServer,
                 auth_middleware: AuthMiddleware,
                 conta_bancaria_api_controller: ContaBancariaAPIController
                ) -> None:
        self.__httpserver = httpserver
        self.__auth_middleware = auth_middleware
        self.__conta_bancaria_api_controller = conta_bancaria_api_controller
        self.salvar()
        self.consultar_varios()
        self.alterar()
        self.consultar()

    def salvar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__httpserver.on(
            "POST",
            "/financeiro/contas_bancaria/salvar",
            lambda http_request: callback(http_request=http_request, callback=self.__conta_bancaria_api_controller.salvar)
        )
    
    def consultar_varios(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__httpserver.on(
            "POST",
            "/financeiro/contas_bancaria/consultar_varios",
            lambda http_request: callback(http_request=http_request, callback=self.__conta_bancaria_api_controller.consultar_varios)
        )

    def alterar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__httpserver.on(
            "POST",
            "/financeiro/contas_bancaria/alterar",
            lambda http_request: callback(http_request=http_request, callback=self.__conta_bancaria_api_controller.alterar)
        )

    def consultar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__httpserver.on(
            "POST",
            "/financeiro/contas_bancaria/consultar",
            lambda http_request: callback(http_request=http_request, callback=self.__conta_bancaria_api_controller.consultar)
        )
