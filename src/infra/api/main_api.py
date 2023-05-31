from src.domain.auth.auth_controller import AuthController
from src.domain.auth.auth_dto_database import AuthDTODataBase
from src.infra.api.application.auth_api_controller import AuthAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.application.routes_api_controller import RoutesAPIController
from src.infra.api.http.flask_http_server import FlaskHttpServer
from src.infra.api.tools.pyjwt_handle import PyJWTHandle
from src.infra.database.pyodbc_connection import PyodbcConnection


connection = PyodbcConnection()
auth_dto_database = AuthDTODataBase(connection)
auth_controller = AuthController(auth_dto_database)
pyjwt_handle = PyJWTHandle()
httpserver = FlaskHttpServer(__name__)
auth_api_controller = AuthAPIController(auth_controller, pyjwt_handle)
auth_middleware = AuthMiddleware(pyjwt_handle, auth_controller)
RoutesAPIController(httpserver, auth_api_controller, auth_middleware)

if __name__ == "__main__":
    httpserver.run()
