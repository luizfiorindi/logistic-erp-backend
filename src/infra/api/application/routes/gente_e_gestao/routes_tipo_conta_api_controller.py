from src.infra.api.application.controllers.gente_e_gestao.tipo_conta_api_controller import TipoContaAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer


BASE_URL = "/gente_e_gestao/tipo_conta"

class RoutesTipoContaAPIController:
    def __init__(self,
                 auth_middleware:AuthMiddleware,
                 http_server:HttpServer,
                 tipo_conta_controller:TipoContaAPIController,
                ) -> None:
        self.__auth_middleware = auth_middleware
        self.__http_server = http_server
        self.__tipo_conta_controller = tipo_conta_controller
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
            lambda http_request: callback(http_request=http_request, callback=self.__tipo_conta_controller.salvar)
        )

    def consultar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/consultar",
            lambda http_request: callback(http_request=http_request, callback=self.__tipo_conta_controller.consultar)
        )

    def alterar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/alterar",
            lambda http_request: callback(http_request=http_request, callback=self.__tipo_conta_controller.alterar)
        )
    
    def excluir(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/excluir",
            lambda http_request: callback(http_request=http_request, callback=self.__tipo_conta_controller.excluir)
        )
    
    def consultar_varios(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/consultar_varios",
            lambda http_request: callback(http_request=http_request, callback=self.__tipo_conta_controller.consultar_varios)
        )