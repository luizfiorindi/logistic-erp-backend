from src.domain.assets.environ_variables import EnvironVariables
from src.domain.auth.auth_controller import AuthController
from src.domain.auth.auth_dto_database import AuthDTODataBase
from src.domain.usuarios.usuarios_controller import UsuarioController
from src.domain.usuarios.usuarios_dto_database import UsuarioDTODataBase
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.flask_http_server import FlaskHttpServer
from src.infra.api.tools.pyjwt_handle import PyJWTHandle
from src.infra.database.pyodbc_connection import PyodbcConnection


class CoreModule:
    def __init__(self, env_var:EnvironVariables) -> None:
        self.__connection = PyodbcConnection()
        self.__pyjwt_handle = PyJWTHandle()
        self.__httpserver = FlaskHttpServer(__name__)
        self.__usuario_dto_database = UsuarioDTODataBase(self.__connection)
        self.__usuario_controller = UsuarioController(self.__usuario_dto_database)
        self.__auth_dto_database = AuthDTODataBase(self.__connection)
        self.__auth_controller = AuthController(self.__auth_dto_database, self.__usuario_controller)
        self.__auth_middleware = AuthMiddleware(self.__pyjwt_handle, self.__auth_controller)
        self.__env_var = env_var
           
    @property
    def get_connection(self):
        return self.__connection
    
    @property
    def get_pyjwt_handle(self):
        return self.__pyjwt_handle
    
    @property
    def get_httpserver(self):
        return self.__httpserver
    
    @property
    def get_usuario_controller(self):
        return self.__usuario_controller
    
    @property
    def get_auth_controller(self):
        return self.__auth_controller
    
    @property
    def get_auth_middleware(self):
        return self.__auth_middleware
    
    @property
    def get_env_var(self):
        return self.__env_var