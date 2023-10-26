from src.infra.api.application.controllers.notificacoes_usuario_api_controller import NotificacoesUsuarioAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer


class RoutesNotificacoesUsuarioAPIController:
    def __init__(self,
                 httpserver: HttpServer,
                 auth_middleware: AuthMiddleware,
                 nt_api_controller: NotificacoesUsuarioAPIController,
                 ) -> None:
        self.__httpserver = httpserver
        self.__auth_middleware = auth_middleware
        self.__nt_api_controller = nt_api_controller
        self.consultar()
        self.consultar_usuario()
        self.adicionar()
        self.remover()

    def consultar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__httpserver.on(
            "POST", 
            "/notificacoes_usuario/consultar",
            lambda http_request: callback(http_request=http_request, callback=self.__nt_api_controller.consultar_notificacoes)
        )
    
    def consultar_usuario(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__httpserver.on(
            "POST",
            "/notificacoes_usuario/consultar_usuario",
            lambda http_request: callback(http_request=http_request, callback=self.__nt_api_controller.consultar_notificacoes_usuario)
        )

    def adicionar(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__httpserver.on(
            "POST",
            "/notificacoes_usuario/adicionar",
            lambda http_request: callback(http_request=http_request, callback=self.__nt_api_controller.adicionar_notificacao)
        )

    def remover(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__httpserver.on(
            "POST",
            "/notificacoes_usuario/remover",
            lambda http_request: callback(http_request=http_request, callback=self.__nt_api_controller.remover_notificacao)
        )