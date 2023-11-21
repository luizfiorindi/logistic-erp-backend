from src.infra.api.application.controllers.auth_api_controller import AuthAPIController
from src.infra.api.application.routes.routes_auth_api_controller import RoutesAuthAPIController
from src.infra.api.modules.core_module import CoreModule


class AuthModule:
    def __init__(self, core_module: CoreModule) -> None:
        self.__httpserver = core_module.get_httpserver
        self.__pyjwt_handle = core_module.get_pyjwt_handle
        self.__auth_controller = core_module.get_auth_controller
        self.__auth_api_controller = AuthAPIController(self.__auth_controller, self.__pyjwt_handle)
        self.__auth_middleware = core_module.get_auth_middleware
        self.__set_routes()
    
    def __set_routes(self):
        RoutesAuthAPIController(self.__httpserver, self.__auth_api_controller, self.__auth_middleware)