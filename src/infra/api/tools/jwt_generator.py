from datetime import timedelta
from src.domain.assets.assets import get_data_atual
from src.domain.assets.environ_variables import EnvironVariables
from src.infra.api.tools.jwt_interface import JWTInterface


class JWTGenerator():
    def __init__(self, jwt: JWTInterface) -> None:
        self.jwt = jwt
        self.env_var = EnvironVariables()
        
    def create_access_token(self, sub: str) -> str:
        date_now = get_data_atual()
        date_exp = date_now + timedelta(minutes=self.env_var.access_token_exp_minutes)
        payload = {
            "iss": self.env_var.base_url,
            "aud": self.env_var.audience,
            "iat": date_now.timestamp(),
            "exp": date_exp.timestamp(),
            "sub": sub
        }
        private_key = self.env_var.private_key
        return self.jwt.encode(payload, private_key, self.env_var.crypto_algorithm)
        

    def create_refresh_token(self, sub: str) -> str:
        date_now = get_data_atual()
        date_exp = date_now + timedelta(minutes=self.env_var.refresh_token_exp_minutes)
        payload = {
            "iss": self.env_var.base_url,
            "aud": self.env_var.audience,
            "iat": date_now.timestamp(),
            "exp": date_exp.timestamp(),
            "sub": sub,
            "refresh": True
        }
        private_key = self.env_var.private_key
        return self.jwt.encode(payload, private_key, self.env_var.crypto_algorithm)
    
    
    def validate_token(self, token: str) -> dict | None:
        try:
            decoded_token = self.jwt.decode(token, self.env_var.public_key, self.env_var.crypto_algorithm, options={"audience": self.env_var.audience})
        except:
            return None
        return decoded_token