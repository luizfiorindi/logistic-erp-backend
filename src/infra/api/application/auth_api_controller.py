from src.infra.api.http.http_server import HttpServer
from src.domain.auth.auth_controller import AuthController
from src.infra.api.tools.jwt_interface import JWTInterface
from src.domain.assets.environ_variables import EnvironVariables
from src.infra.api.tools.jwt_generator import JWTGenerator
from src.domain.assets.assets import get_data_atual
from datetime import timedelta

class AuthAPIController:
    def __init__(self, httpserver: HttpServer, auth_controller: AuthController, jwt: JWTInterface) -> None:
        self.httpserver = httpserver
        self.auth_controller = auth_controller
        self.jwt_generator = JWTGenerator(jwt)
        self.env_var = EnvironVariables()
        self.httpserver.on("POST", "/login", self.login)
        
    def login(self, req: dict):
        id_usuario = req.get("id_usuario")
        senha = req.get("senha")
        if id_usuario is None or senha is None:
            return "Parâmetros incorretos", 415
        valida_login = self.auth_controller.login(id_usuario, senha)
        if not valida_login == True:
            return {
                "acesso": False,
                "access_token": None,
                "refresh_token": None,
                "msg": valida_login
            }, 401
        access_token = self.jwt_generator.create_access_token(str(id_usuario).upper())
        refresh_token = self.jwt_generator.create_refresh_token(str(id_usuario).upper())
        return {
            "acesso": True,
            "access_token": access_token,
            "refresh_token": refresh_token,
            "msg": ""
        }
    
    