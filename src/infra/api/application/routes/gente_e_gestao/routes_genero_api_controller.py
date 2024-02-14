from src.infra.api.application.controllers.gente_e_gestao.genero_api_controller import GeneroAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer


class RoutesGeneroAPIController:
    def __init__(self,
                 auth_middleware:AuthMiddleware,
                 http_server:HttpServer,
                 controller: GeneroAPIController,
                ) -> None:
        self.__auth_middleware = auth_middleware
        self.__http_server = http_server
        self.__controller = controller
        self.salvar()
        self.excluir()
        self.consultar()
        self.consultar_varios()
        self.alterar()

    def salvar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/gente_e_gestao/genero/salvar",
            lambda http_request: callback(http_request=http_request, callback=self.__controller.salvar)
        )

    def excluir(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/gente_e_gestao/genero/excluir",
            lambda http_request: callback(http_request=http_request, callback=self.__controller.excluir)
        )

    def consultar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/gente_e_gestao/genero/consultar",
            lambda http_request: callback(http_request=http_request, callback=self.__controller.consultar)
        )

    def consultar_varios(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/gente_e_gestao/genero/consultar_varios",
            lambda http_request: callback(http_request=http_request, callback=self.__controller.consultar_varios)
        )

    def alterar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            "/gente_e_gestao/genero/alterar",
            lambda http_request: callback(http_request=http_request, callback=self.__controller.alterar)
        )
