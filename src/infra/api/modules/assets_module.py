from src.infra.api.modules.assets.export_xls_module import ExportXLSModule
from src.infra.api.modules.core_module import CoreModule


class AssetsModule:
    def __init__(self, core_module:CoreModule) -> None:
        ExportXLSModule(core_module)