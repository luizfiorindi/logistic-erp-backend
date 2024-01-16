from src.domain.financeiro.caixinha.alterar_caixinha import AlterarCaixinha
from src.domain.financeiro.caixinha.caixinha_repository_database import CaixinhaRepositoryDataBase
from src.domain.financeiro.caixinha.consultar_caixinha import ConsultarCaixinha
from src.domain.financeiro.caixinha.excluir_caixinha import ExcluirCaixinha
from src.domain.financeiro.caixinha.exportar_xls_caixinha import ExportarXLSCaixinha
from src.domain.financeiro.caixinha.salvar_caixinha import SalvarCaixinha
from src.infra.api.application.controllers.financeiro.caixinha_api_controller import CaixinhaAPIController
from src.infra.api.application.routes.financeiro.routes_caixinha_api_controller import RoutesCaixinhaAPIController
from src.infra.api.modules.core_module import CoreModule
from pathlib import Path


class CaixinhaModule:
    def __init__(self, core_module:CoreModule) -> None:
        self.__repository = CaixinhaRepositoryDataBase(core_module.get_connection)
        self.__salvar_caixinha = SalvarCaixinha(self.__repository)
        self.__alterar_caixinha = AlterarCaixinha(self.__repository)
        self.__excluir_caixinha = ExcluirCaixinha(self.__repository)
        self.__consultar_caixinha = ConsultarCaixinha(self.__repository)
        self.__storage_path = core_module.get_env_var.storage_path
        self.__exportar_xls_caixinha = ExportarXLSCaixinha(Path(self.__storage_path))
        self.__caixinha_controller = CaixinhaAPIController(core_module.get_auth_controller, 
                                                           self.__salvar_caixinha, 
                                                           self.__alterar_caixinha,
                                                           self.__excluir_caixinha,
                                                           self.__consultar_caixinha,
                                                           self.__exportar_xls_caixinha,
                                                           core_module.get_env_var
                                                          )
        RoutesCaixinhaAPIController(core_module.get_httpserver, core_module.get_auth_middleware, self.__caixinha_controller)