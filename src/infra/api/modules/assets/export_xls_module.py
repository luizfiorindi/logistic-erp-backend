from src.infra.api.application.assets.export_xls_api_controller import ExportXLSAPIController
from src.infra.api.application.routes.assets.routes_export_xls_api_controller import RoutesExportXLSAPIController
from src.infra.api.modules.core_module import CoreModule


class ExportXLSModule:
    def __init__(self, core_module:CoreModule) -> None:
        controller = ExportXLSAPIController(core_module.get_env_var)
        RoutesExportXLSAPIController(core_module.get_auth_middleware, 
                                     core_module.get_httpserver, 
                                     controller
                                    )