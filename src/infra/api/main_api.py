from src.infra.api.http.flask_http_server import FlaskHttpServer
from src.infra.database.pyodbc_connection import PyodbcConnection
from src.domain.auth.auth_dto_database import AuthDTODataBase
from src.infra.api.application.auth_api_controller import AuthAPIController
from src.domain.auth.auth_controller import AuthController


connection = PyodbcConnection()
auth_dto_database = AuthDTODataBase(connection)
auth_controller = AuthController(auth_dto_database)
httpserver = FlaskHttpServer(__name__)
AuthAPIController(httpserver, auth_controller)

if __name__ == "__main__":
    httpserver.run()
