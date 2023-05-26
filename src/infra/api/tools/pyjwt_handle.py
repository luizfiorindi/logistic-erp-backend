from src.infra.api.tools.jwt_interface import JWTInterface
import jwt


class PyJWTHandle(JWTInterface):
    def __init__(self) -> None:
        super().__init__()

    def encode(self, payload: dict, secret: str, algorithm: str) -> str:
        return jwt.encode(payload, secret, algorithm)

    def decode(self, encoded_jwt: str, secret: str, algorithm: str, options: dict | None = None) -> dict | None:
        audience = None        
        if options is not None:
            audience = options.get("audience")
        return jwt.decode(encoded_jwt, secret, [algorithm], audience=audience, options=options)