from src.infra.api.application.controllers.usuarios_api_controller import UsuariosAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer


class RoutesUsuariosAPIController:
    def __init__(
            self,
            httpserver: HttpServer,
            auth_middleware: AuthMiddleware,
            usuarios_api_controller: UsuariosAPIController,
            
    ) -> None:
        self.http_server = httpserver
        self.auth_middleware = auth_middleware
        self.usuarios_api_controller = usuarios_api_controller
        self.salvar()
        self.excluir()
        self.consultar()
        self.alterar()
        self.alterar_senha()
        self.consultar_usuarios()
    
    def salvar(self) -> None:
        callback = self.auth_middleware.valida_acesso
        self.http_server.on(
            "POST",
            "/usuarios/salvar",
            lambda req, authorization, ip:callback(req=req, authorization=authorization, ip=ip, callback=self.usuarios_api_controller.salvar)
        )

    def excluir(self) -> None:
        callback = self.auth_middleware.valida_acesso
        self.http_server.on(
             "POST",
             "/usuarios/excluir",
             lambda req, authorization, ip:callback(req=req, authorization=authorization, ip=ip, callback=self.usuarios_api_controller.excluir)
        )
    
    def consultar(self) -> None:
        callback = self.auth_middleware.valida_acesso
        self.http_server.on(
            "POST",
            "/usuarios/consultar",
            lambda req, authorization, ip:callback(req=req, authorization=authorization, ip=ip, callback=self.usuarios_api_controller.consultar)
        )
    
    def alterar(self) -> None:
        callback = self.auth_middleware.valida_acesso
        self.http_server.on(
            "POST",
            "/usuarios/alterar",
            lambda req, authorization, ip:callback(req=req, authorization=authorization, ip=ip, callback=self.usuarios_api_controller.alterar)
        )

    def alterar_senha(self) -> None:
        callback = self.auth_middleware.valida_acesso
        self.http_server.on(
            "POST",
            "/usuarios/alterar_senha",
            lambda req, authorization, ip:callback(req=req, authorization=authorization, ip=ip, callback=self.usuarios_api_controller.altera_senha)
        )
    
    def consultar_usuarios(self) -> None:
        callback = self.auth_middleware.valida_acesso
        self.http_server.on(
            "POST",
            "/usuarios/consultar_varios",
            lambda req, authorization, ip:callback(req=req, authorization=authorization, ip=ip, callback=self.usuarios_api_controller.consultar_usuarios)
        )
        