import os
from dotenv import load_dotenv

load_dotenv(override=True)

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
        self._environment = os.getenv("ENVIRONMENT")
        self._email_host = os.getenv("EMAIL_HOST")
        self._email_port = os.getenv("EMAIL_PORT")
        self._email_password = os.getenv("EMAIL_PASSWORD")
        self._email_from = os.getenv("EMAIL_FROM")
        self._email_replyto = os.getenv("EMAIL_REPLYTO")
        self._storage_path = os.getenv("STORAGE_PATH")
        self._storage_url = os.getenv("STORAGE_URL")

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
        return '' if self._timezone is None else self._timezone

    @property
    def public_key(self):
        return '' if self._public_key is None else self._public_key

    @property
    def private_key(self):
        return '' if self._private_key is None else self._private_key
        
    @property
    def access_token_exp_minutes(self):
        return 0 if self._access_token_exp_minutes is None else float(self._access_token_exp_minutes)

    @property
    def refresh_token_exp_minutes(self):
        return 0 if self._refresh_token_exp_minutes is None else float(self._refresh_token_exp_minutes)

    @property
    def base_url(self):
        return self._base_url

    @property
    def audience(self):
        return self._audience

    @property
    def crypto_algorithm(self):
        return '' if self._crypto_algorithm is None else self._crypto_algorithm

    @property
    def base_path_log(self):
        return '' if self._base_path_log is None else self._base_path_log
    
    @property
    def environment(self):
        return '' if self._environment is None else self._environment
    
    @property
    def email_host(self):
        return '' if self._email_host is None else self._email_host

    @property
    def email_port(self):
        return 0 if self._email_port is None else int(self._email_port)
    
    @property
    def email_password(self):
        return '' if self._email_password is None else self._email_password
    
    @property
    def email_from(self):
        return '' if self._email_from is None else self._email_from
    
    @property
    def email_replyto(self):
        return '' if self._email_replyto is None else self._email_replyto
    
    @property
    def storage_path(self):
        return '' if self._storage_path is None else self._storage_path
    
    @property
    def storage_url(self):
        return '' if self._storage_url is None else self._storage_url