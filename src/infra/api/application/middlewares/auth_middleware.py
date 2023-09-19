from src.domain.auth.auth_controller import AuthController
from src.infra.api.tools.jwt_generator import JWTGenerator
from src.infra.api.tools.jwt_interface import JWTInterface
from typing import Callable


class AuthMiddleware:
    def __init__(self, jwt: JWTInterface, auth_controller: AuthController) -> None:
        self.jwt = jwt
        self.jwt_generator = JWTGenerator(self.jwt)
        self.auth_controller = auth_controller

    def valida_acesso(self, req: dict, authorization, ip, callback: Callable):
        try:
            token = authorization.token
        except Exception:
            return {"msg": "'Authorization:Bearer token' não informado."}, 400
        decoded_token = self.jwt_generator.validate_token(token)
        if decoded_token is None:
            return {"msg": "Acesso não autorizado."}, 401
        if self.auth_controller.usuario_acessos(decoded_token["sub"]) is None:
            return {"msg": "Acesso não autorizado."}, 401
        req["id_sub"] = decoded_token["sub"]
        return callback(req=req, authorization=authorization, ip=ip)
