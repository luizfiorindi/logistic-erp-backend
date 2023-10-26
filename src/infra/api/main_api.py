from src.domain.assets.environ_variables import EnvironVariables
from src.domain.assets.log_config import LOGConfig
from src.domain.auth.auth_controller import AuthController
from src.domain.auth.auth_dto_database import AuthDTODataBase
from src.domain.usuarios.notificacoes_usuario_controller import NotificacoesUsuarioController
from src.domain.usuarios.notificacoes_usuario_dto_database import NotificacoesUsuarioDTODataBase
from src.domain.usuarios.perfil_acessos_controller import PerfilAcessoController
from src.domain.usuarios.perfil_acessos_dto_database import PerfilAcessoDTODataBase
from src.domain.usuarios.perfil_usuarios_controller import PerfilUsuarioController
from src.domain.usuarios.perfil_usuarios_dto_data_base import PerfilUsuarioDTODataBase
from src.domain.usuarios.usuarios_controller import UsuarioController
from src.domain.usuarios.usuarios_dto_database import UsuarioDTODataBase
from src.infra.api.application.controllers.auth_api_controller import AuthAPIController
from src.infra.api.application.controllers.notificacoes_usuario_api_controller import NotificacoesUsuarioAPIController
from src.infra.api.application.controllers.perfil_acessos_api_controller import PerfilAcessosAPIController
from src.infra.api.application.controllers.perfil_usuario_api_controller import PerfilUsuarioAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.application.routes.routes_auth_api_controller import RoutesAuthAPIController
from src.infra.api.application.controllers.usuarios_api_controller import UsuariosAPIController
from src.infra.api.application.routes.routes_notificacoes_usuario_api_controller import RoutesNotificacoesUsuarioAPIController
from src.infra.api.application.routes.routes_perfil_acessos_api_controller import RoutesPerfilAcessosAPIController
from src.infra.api.application.routes.routes_perfil_usuario_api_controller import RoutesPerfilUsuarioAPIController
from src.infra.api.application.routes.routes_usuarios_api_controller import RoutesUsuariosAPIController
from src.infra.api.http.flask_http_server import FlaskHttpServer
from src.infra.api.tools.pyjwt_handle import PyJWTHandle
from src.infra.database.pyodbc_connection import PyodbcConnection


# environment
env_var = EnvironVariables()
if env_var.environment == "production":
    LOGConfig().set_log(env_var.base_path_log + "logs.log")

# connection
connection = PyodbcConnection()

# auth dto
auth_dto_database = AuthDTODataBase(connection)

# usuario
usuario_dto_database = UsuarioDTODataBase(connection)
usuario_controller = UsuarioController(usuario_dto_database)

# auth controller
auth_controller = AuthController(auth_dto_database, usuario_controller)

# infra
pyjwt_handle = PyJWTHandle()
httpserver = FlaskHttpServer(__name__)

# perfil acessos
perfil_acessos_dto = PerfilAcessoDTODataBase(connection)
perfil_acessos_controller = PerfilAcessoController(perfil_acessos_dto)

# perfil usuário
perfil_usuario_dto = PerfilUsuarioDTODataBase(connection)
perfil_usuario_controller = PerfilUsuarioController(perfil_usuario_dto)

# notificações usuário
notificacoes_usuario_dto = NotificacoesUsuarioDTODataBase(connection)
notificacoes_usuario_controller = NotificacoesUsuarioController(notificacoes_usuario_dto)

# API controllers
auth_api_controller = AuthAPIController(auth_controller, pyjwt_handle)
auth_middleware = AuthMiddleware(pyjwt_handle, auth_controller)
usuarios_api_controller = UsuariosAPIController(usuario_controller, auth_controller)
perfil_acessos_api_controller = PerfilAcessosAPIController(perfil_acessos_controller, auth_controller)
perfil_usuario_api_controller = PerfilUsuarioAPIController(perfil_usuario_controller, auth_controller, perfil_acessos_controller)
notificacoes_usuario_api_controller = NotificacoesUsuarioAPIController(notificacoes_usuario_controller, auth_controller)

# API routes
RoutesAuthAPIController(httpserver, auth_api_controller, auth_middleware)
RoutesUsuariosAPIController(httpserver, auth_middleware, usuarios_api_controller)
RoutesPerfilAcessosAPIController(httpserver, auth_middleware, perfil_acessos_api_controller)
RoutesPerfilUsuarioAPIController(httpserver, auth_middleware, perfil_usuario_api_controller)
RoutesNotificacoesUsuarioAPIController(httpserver, auth_middleware, notificacoes_usuario_api_controller)

if __name__ == "__main__":
    httpserver.run()
