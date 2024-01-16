from src.infra.api.application.controllers.financeiro.caixinha_api_controller import CaixinhaAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer


class RoutesCaixinhaAPIController:
    def __init__(self,
                 http_server:HttpServer,
                 auth_middleware:AuthMiddleware,
                 caixinha_controller:CaixinhaAPIController
                ) -> None:
        self.__http_server = http_server
        self.__auth_middleware = auth_middleware
        self.__caixinha_controller = caixinha_controller
        self.salvar()
        self.alterar()
        self.excluir()
        self.consultar()
        self.exportar_xls()

    def salvar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/caixinha/salvar",
            lambda http_request: callback(http_request=http_request, callback=self.__caixinha_controller.salvar)
        )
    
    def alterar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/caixinha/alterar",
            lambda http_request: callback(http_request=http_request, callback=self.__caixinha_controller.alterar)
        )
    
    def excluir(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/caixinha/excluir",
            lambda http_request: callback(http_request=http_request, callback=self.__caixinha_controller.excluir)
        )

    def consultar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/caixinha/consultar",
            lambda http_request: callback(http_request=http_request, callback=self.__caixinha_controller.consultar)
        )

    def exportar_xls(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/caixinha/exportar_xls",
            lambda http_request: callback(http_request=http_request, callback=self.__caixinha_controller.exportar_xls)
        )
