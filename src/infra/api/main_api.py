from src.domain.auth.auth_controller import AuthController
from src.domain.auth.auth_dto_database import AuthDTODataBase
from src.infra.api.application.auth_api_controller import AuthAPIController
from src.infra.api.http.flask_http_server import FlaskHttpServer
from src.infra.api.tools.pyjwt_handle import PyJWTHandle
from src.infra.database.pyodbc_connection import PyodbcConnection

connection = PyodbcConnection()
auth_dto_database = AuthDTODataBase(connection)
auth_controller = AuthController(auth_dto_database)
pyjwt_handle = PyJWTHandle()
httpserver = FlaskHttpServer(__name__)
AuthAPIController(httpserver, auth_controller, pyjwt_handle)

if __name__ == "__main__":
    httpserver.run()
