from src.infra.api.application.controllers.gente_e_gestao.colaborador_api_controller import ColaboradorAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer


BASE_URL = "/gente_e_gestao/colaborador"

class RoutesColaboradorAPIController:
    def __init__(self,
                 auth_middleware:AuthMiddleware,
                 http_server:HttpServer,
                 colaborador_controller:ColaboradorAPIController
                ) -> None:
        self.__auth_middleware = auth_middleware
        self.__http_server = http_server
        self.__colaborador_controller = colaborador_controller
        self.salvar()
        self.consultar_varios()
        self.alterar()
        self.consultar()

    def salvar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/salvar",
            lambda http_request: callback(http_request=http_request, callback=self.__colaborador_controller.salvar)
        )

    def consultar_varios(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/consultar_varios",
            lambda http_request: callback(http_request=http_request, callback=self.__colaborador_controller.consultar_varios)
        )
    
    def alterar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/alterar",
            lambda http_request: callback(http_request=http_request, callback=self.__colaborador_controller.alterar)
        )

    def consultar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/consultar",
            lambda http_request: callback(http_request=http_request, callback=self.__colaborador_controller.consultar)
        )
