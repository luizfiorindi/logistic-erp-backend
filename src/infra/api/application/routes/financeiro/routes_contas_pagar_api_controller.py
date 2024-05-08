from src.infra.api.application.controllers.financeiro.contas_pagar_api_controller import ContasPagarAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer

BASE_URL = "/financeiro/contas_pagar"

class RoutesContasPagarAPIController:
    def __init__(self,
                 auth_middleware:AuthMiddleware,
                 http_server:HttpServer,
                 controller:ContasPagarAPIController
                ) -> None:
        self.__auth_middleware = auth_middleware
        self.__http_server = http_server
        self.__controller = controller
        self.lancar()
        self.consultar_varios()
        self.alterar()
        self.excluir()
        self.consultar()
        self.alterar_status()
        self.aprovar()
        self.baixar()
        self.cancelar_baixa()

    def lancar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/lancar",
            lambda http_request: callback(http_request=http_request, callback=self.__controller.lancar)
        )
    
    def consultar_varios(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/consultar_varios",
            lambda http_request: callback(http_request=http_request, callback=self.__controller.consultar_varios)
        )

    def alterar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/alterar",
            lambda http_request: callback(http_request=http_request, callback=self.__controller.alterar)
        )

    def excluir(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/excluir",
            lambda http_request: callback(http_request=http_request, callback=self.__controller.excluir)
        )

    def consultar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/consultar",
            lambda http_request: callback(http_request=http_request, callback=self.__controller.consultar)
        )

    def alterar_status(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/alterar_status",
            lambda http_request: callback(http_request=http_request, callback=self.__controller.alterar_status)
        )

    def aprovar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/aprovar",
            lambda http_request: callback(http_request=http_request, callback=self.__controller.aprovar)
        )
    
    def baixar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/baixar",
            lambda http_request: callback(http_request=http_request, callback=self.__controller.baixar)
        )
    
    def cancelar_baixa(self) ->  None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/cancelar_baixa",
            lambda http_request: callback(http_request=http_request, callback=self.__controller.cancelar_baixa)
        )
