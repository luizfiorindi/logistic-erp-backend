from src.domain.usuarios.notificacoes_usuario_controller import NotificacoesUsuarioController
from src.domain.usuarios.notificacoes_usuario_dto_database import NotificacoesUsuarioDTODataBase
from src.domain.usuarios.perfil_acessos_controller import PerfilAcessoController
from src.domain.usuarios.perfil_acessos_dto_database import PerfilAcessoDTODataBase
from src.domain.usuarios.perfil_usuarios_controller import PerfilUsuarioController
from src.domain.usuarios.perfil_usuarios_dto_data_base import PerfilUsuarioDTODataBase
from src.infra.api.application.controllers.notificacoes_usuario_api_controller import NotificacoesUsuarioAPIController
from src.infra.api.application.controllers.perfil_acessos_api_controller import PerfilAcessosAPIController
from src.infra.api.application.controllers.perfil_usuario_api_controller import PerfilUsuarioAPIController
from src.infra.api.application.controllers.usuarios_api_controller import UsuariosAPIController
from src.infra.api.application.routes.routes_notificacoes_usuario_api_controller import RoutesNotificacoesUsuarioAPIController
from src.infra.api.application.routes.routes_perfil_acessos_api_controller import RoutesPerfilAcessosAPIController
from src.infra.api.application.routes.routes_perfil_usuario_api_controller import RoutesPerfilUsuarioAPIController
from src.infra.api.application.routes.routes_usuarios_api_controller import RoutesUsuariosAPIController
from src.infra.api.modules.core_module import CoreModule


class UsuariosModule:
    def __init__(self, core_module: CoreModule) -> None:
        self.__connection = core_module.get_connection
        self.__httpserver = core_module.get_httpserver
        self.__auth_middleware = core_module.get_auth_middleware
        self.__usuario_controller = core_module.get_usuario_controller
        self.__auth_controller = core_module.get_auth_controller
        self.__perfil_acessos_dto = PerfilAcessoDTODataBase(self.__connection)
        self.__perfil_acessos_controller = PerfilAcessoController(self.__perfil_acessos_dto)
        self.__perfil_usuario_dto = PerfilUsuarioDTODataBase(self.__connection)
        self.__perfil_usuario_controller = PerfilUsuarioController(self.__perfil_usuario_dto)
        self.__notificacoes_usuario_dto = NotificacoesUsuarioDTODataBase(self.__connection)
        self.__notificacoes_usuario_controller = NotificacoesUsuarioController(self.__notificacoes_usuario_dto)
        self.__usuarios_api_controller = UsuariosAPIController(self.__usuario_controller, self.__auth_controller)
        self.__perfil_acessos_api_controller = PerfilAcessosAPIController(self.__perfil_acessos_controller, self.__auth_controller)
        self.__perfil_usuario_api_controller = PerfilUsuarioAPIController(self.__perfil_usuario_controller, self.__auth_controller, self.__perfil_acessos_controller)
        self.__notificacoes_usuario_api_controller = NotificacoesUsuarioAPIController(self.__notificacoes_usuario_controller, self.__auth_controller)
        self.__set_routes()

    def __set_routes(self):
        RoutesUsuariosAPIController(self.__httpserver, self.__auth_middleware, self.__usuarios_api_controller)
        RoutesPerfilAcessosAPIController(self.__httpserver, self.__auth_middleware, self.__perfil_acessos_api_controller)
        RoutesPerfilUsuarioAPIController(self.__httpserver, self.__auth_middleware, self.__perfil_usuario_api_controller)
        RoutesNotificacoesUsuarioAPIController(self.__httpserver, self.__auth_middleware, self.__notificacoes_usuario_api_controller)
