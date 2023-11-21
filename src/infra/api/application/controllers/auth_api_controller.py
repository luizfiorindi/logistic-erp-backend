from src.domain.auth.auth_controller import AuthController
from src.infra.api.http.http_request import HttpRequest
from src.infra.api.tools.jwt_interface import JWTInterface
from src.domain.assets.environ_variables import EnvironVariables
from src.infra.api.tools.jwt_generator import JWTGenerator


class AuthAPIController:
    def __init__(self, auth_controller: AuthController, jwt: JWTInterface) -> None:
        self.auth_controller = auth_controller
        self.jwt_generator = JWTGenerator(jwt)
        self.env_var = EnvironVariables()

    def login(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data.get("id_usuario")
        senha = data.get("senha")
        if id_usuario is None or senha is None:
            return {"msg": "Parâmetros incorretos"}, 415
        valida_login = self.auth_controller.login(id_usuario, senha)
        if valida_login is not True:
            return {
                "acesso": False,
                "access_token": None,
                "refresh_token": None,
                "msg": valida_login
            }, 401
        
        sub = str(id_usuario).upper()
        access_token = self.jwt_generator.create_access_token(sub)
        refresh_token = self.jwt_generator.create_refresh_token(sub)
        
        return {
            "acesso": True,
            "access_token": access_token,
            "refresh_token": refresh_token,
            "msg": ""
        }

    def atualiza_token(self, http_request:HttpRequest):
        authorization = http_request.authorization
        try:
            token = authorization.token
        except Exception:
            return {"msg": "'Authorization:Bearer token' não informado."}, 400
        decoded_token = self.jwt_generator.validate_token(token)
        if decoded_token is None or not decoded_token.get("refresh"):
            return {"msg": "Acesso não autorizado"}, 400
        access_token = self.jwt_generator.create_access_token(decoded_token["sub"])
        refresh_token = self.jwt_generator.create_refresh_token(decoded_token["sub"])
        return {
            "access_token": access_token,
            "refresh_token": refresh_token
        }

    def alterar_senha(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data.get("id_usuario")
        senha = data.get("senha")
        nova_senha = data.get("nova_senha")
        if id_usuario is None or senha is None or nova_senha is None:
            return {"msg": "Parâmetros incorretos."}, 415
        retorno = self.auth_controller.alterar_senha(id_usuario, senha,
                                                     nova_senha)
        if retorno is not True:
            return {
                "msg": retorno,
                "status": False
            }, 400
        return {
            "msg": "Senha alterada com sucesso.",
            "status": True
        }

    def usuario_acessos(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data.get("id_usuario")
        if id_usuario is None:
            return {"msg": "Parâmetros incorretos."}, 415
        acessos = self.auth_controller.usuario_acessos(id_usuario)
        return {"acessos": acessos}

    def recupera_senha_token(self, http_request:HttpRequest):
        data:dict = http_request.data
        ip = http_request.ip
        id_usuario = data.get("id_usuario")
        if id_usuario is None or ip is None:
            return {"msg": "Parâmetros incorretos."}, 415
        token_enviado = self.auth_controller.recuperar_senha(id_usuario, ip)
        if token_enviado is not True:
            return {"msg": token_enviado}, 400
        return {"msg": "Token enviado com sucesso"}

    def valida_token_senha(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data.get("id_usuario")
        token = data.get("token")
        if id_usuario is None or token is None:
            return {"msg": "Parâmetros incorretos."}, 415
        validado = self.auth_controller.validar_token_senha(id_usuario, token)
        if validado is False:
            return {"msg": "Token inválido"}, 400
        return {"msg": "Token validado"}

    def altera_senha_token(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data.get("id_usuario")
        nova_senha = data.get("nova_senha")
        if id_usuario is None or nova_senha is None:
            return {"msg": "Parâmetros incorretos."}, 415
        retorno = self.auth_controller.alterar_senha_token(id_usuario, nova_senha)
        if retorno is not True:
            return {"msg": retorno}, 400
        return {"msg": "Senha alterada"}
