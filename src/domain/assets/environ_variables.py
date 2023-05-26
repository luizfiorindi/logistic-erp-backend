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