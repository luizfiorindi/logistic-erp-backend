from src.infra.api.application.controllers.financeiro.plano_contas_api_controller import PlanoContasAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer


class RoutesPlanoContasAPIController:
    def __init__(self, 
                 http_server:HttpServer,
                 auth_middleware: AuthMiddleware, 
                 plano_contas_api_controller:PlanoContasAPIController
                ) -> None:
        self.__http_server = http_server
        self.__auth_middleware = auth_middleware
        self.__plano_contas_api_controller = plano_contas_api_controller
        self.salvar()
        self.consultar_varios()
        self.consultar()
        self.alterar()

    def salvar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/plano_contas/salvar",
            lambda http_request: callback(http_request=http_request, callback=self.__plano_contas_api_controller.salvar)
        )

    def consultar_varios(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/plano_contas/consultar_varios",
            lambda http_request: callback(http_request=http_request, callback=self.__plano_contas_api_controller.consultar_varios)
        )

    def consultar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/plano_contas/consultar",
            lambda http_request: callback(http_request=http_request, callback=self.__plano_contas_api_controller.consultar)
        )

    def alterar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/plano_contas/alterar",
            lambda http_request: callback(http_request=http_request, callback=self.__plano_contas_api_controller.alterar)
        )
