from src.infra.api.application.assets.export_xls_api_controller import ExportXLSAPIController
from src.infra.api.application.middlewares.auth_middleware import AuthMiddleware
from src.infra.api.http.http_server import HttpServer

BASE_URL = "/assets/export_xls"

class RoutesExportXLSAPIController:
    def __init__(self, 
                 auth_middleware:AuthMiddleware,
                 http_server:HttpServer,
                 controller:ExportXLSAPIController,
                ) -> None:
        self.__auth_middleware = auth_middleware
        self.__http_server = http_server
        self.__controller = controller
        self.export_xls()

    def export_xls(self) -> None:
        callback = self.__auth_middleware.valida_acesso
        self.__http_server.on(
            "POST",
            f"{BASE_URL}/export",
            lambda http_request: callback(http_request=http_request, callback=self.__controller.export_xls)
        )
