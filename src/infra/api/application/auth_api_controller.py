from src.infra.api.http.http_server import HttpServer
from src.domain.auth.auth_controller import AuthController


class AuthAPIController:
    def __init__(self, httpserver: HttpServer, auth_controller: AuthController) -> None:
        self.httpserver = httpserver
        self.auth_controller = auth_controller
        self.httpserver.on("POST", "/login",self.login)
        
    def login(self, req):
        data = req.get_json()
        valida_login = self.auth_controller.login(data["id_usuario"], data["senha"])
        if not valida_login == True:
            return {
                "acesso": False,
                "token": None,
                "msg": valida_login
            }
        return {
            "acesso": True,
            "token": "",
            "msg": ""
        }
        