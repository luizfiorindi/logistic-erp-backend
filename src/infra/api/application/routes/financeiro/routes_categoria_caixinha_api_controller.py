from src.infra.api.application.controllers.financeiro.categoria_caixinha_api_controller import CategoriaCaixinhaAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer


class RoutesCategoriaCaixinhaAPIController:
    def __init__(self, 
                 http_server:HttpServer,
                 auth_middleware:AuthMiddleware,
                 categoria_controller:CategoriaCaixinhaAPIController
                ) -> None:
        self.__http_server = http_server
        self.__auth_middleware = auth_middleware
        self.__categoria_controller = categoria_controller
        self.salvar()
        self.alterar()
        self.consultar()
        self.consultar_varios()
    
    def salvar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/categoria_caixinha/salvar",
            lambda http_request: callback(http_request=http_request, callback=self.__categoria_controller.salvar)
        )

    def alterar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/categoria_caixinha/alterar",
            lambda http_request: callback(http_request=http_request, callback=self.__categoria_controller.alterar)
        )
    
    def consultar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/categoria_caixinha/consultar",
            lambda http_request: callback(http_request=http_request, callback=self.__categoria_controller.consultar)
        )

    def consultar_varios(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/financeiro/categoria_caixinha/consultar_varios",
            lambda http_request: callback(http_request=http_request, callback=self.__categoria_controller.consultar_varios)
        )
