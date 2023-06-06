import os
from dotenv import load_dotenv


load_dotenv()

class EnvironVariables():
    def __init__(self) -> None:
        self._driver = os.getenv("DRIVER")
        self._server = os.getenv("SERVER")
        self._database = os.getenv("DATABASE")
        self._uid = os.getenv("UID")
        self._pwd = os.getenv("PWD")
        self._timezone = os.getenv("TIMEZONE")
        self._public_key = os.getenv("PUBLIC_KEY")
        self._private_key = os.getenv("PRIVATE_KEY")
        self._access_token_exp_minutes = os.getenv("ACCESS_TOKEN_EXP_MINUTES")
        self._refresh_token_exp_minutes = os.getenv("REFRESH_TOKEN_EXP_MINUTES")
        self._base_url = os.getenv("BASE_URL")
        self._audience = os.getenv("AUDIENCE")
        self._crypto_algorithm = os.getenv("CRYPTO_ALGORITHM")
        self._base_path_log = os.getenv("BASE_PATH_LOG")

    @property
    def driver(self):
        return self._driver
    
    @property
    def server(self):
        return self._server
    
    @property
    def database(self):
        return self._database
    
    @property
    def uid(self):
        return self._uid
    
    @property
    def pwd(self):
        return self._pwd
    
    @property
    def timezone(self):
        return self._timezone
    
    @property
    def public_key(self):
        return self._public_key
    
    @property
    def private_key(self):
        return self._private_key
    
    @property
    def access_token_exp_minutes(self):
        return self._access_token_exp_minutes
    
    @property
    def refresh_token_exp_minutes(self):
        return self._refresh_token_exp_minutes
    
    @property
    def base_url(self):
        return self._base_url
    
    @property
    def audience(self):
        return self._audience
    
    @property
    def crypto_algorithm(self):
        return self._crypto_algorithm
    
    @property
    def base_path_log(self):
        return self._base_path_log