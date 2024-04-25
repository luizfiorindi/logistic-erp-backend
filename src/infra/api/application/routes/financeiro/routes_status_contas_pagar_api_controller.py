from src.infra.api.application.controllers.financeiro.status_contas_pagar_api_controller import StatusContasPagarAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer

BASE_URL = "/financeiro/status_contas_pagar"

class RoutesStatusContasPagarAPIController:
    def __init__(self,
                 http_server:HttpServer,
                 auth_middleware: AuthMiddleware,
                 status_contas_pagar_controller:StatusContasPagarAPIController
                ) -> None:
        self.__http_server = http_server
        self.__auth_middleware = auth_middleware
        self.__status_contas_pagar_controller = status_contas_pagar_controller
        self.salvar()
        self.consultar()
        self.alterar()
        self.excluir()
        self.consultar_varios()
    
    def salvar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/salvar",
            lambda http_request: callback(http_request=http_request, callback=self.__status_contas_pagar_controller.salvar)
        )

    def consultar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/consultar",
            lambda http_request: callback(http_request=http_request, callback=self.__status_contas_pagar_controller.consultar)
        )

    def alterar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/alterar",
            lambda http_request: callback(http_request=http_request, callback=self.__status_contas_pagar_controller.alterar)
        )
    
    def excluir(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/excluir",
            lambda http_request: callback(http_request=http_request, callback=self.__status_contas_pagar_controller.excluir)
        )

    def consultar_varios(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/consultar_varios",
            lambda http_request: callback(http_request=http_request, callback=self.__status_contas_pagar_controller.consultar_varios)
        )
