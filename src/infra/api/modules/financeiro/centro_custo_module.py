from src.domain.financeiro.centro_custo.alterar_centro_custo import AlterarCentroCusto
from src.domain.financeiro.centro_custo.centro_custo_repository_database import CentroCustoRepositoryDataBase
from src.domain.financeiro.centro_custo.consultar_centro_custo import ConsultarCentroCusto
from src.domain.financeiro.centro_custo.consultar_varios_centro_custo import ConsultarVariosCentroCusto
from src.domain.financeiro.centro_custo.salvar_centro_custo import SalvarCentroCusto
from src.infra.api.application.controllers.financeiro.centro_custo_api_controller import CentroCustoAPIController
from src.infra.api.application.routes.financeiro.routes_centro_custo_api_controller import RoutesCentroCustoAPIController
from src.infra.api.modules.core_module import CoreModule


class CentroCustoModule:
    def __init__(self, core_module:CoreModule) -> None:
        self.__repository = CentroCustoRepositoryDataBase(core_module.get_connection)
        self.__salvar_centro_custo = SalvarCentroCusto(self.__repository)
        self.__consultar_varios_centro_custo = ConsultarVariosCentroCusto(self.__repository)
        self.__alterar_centro_custo = AlterarCentroCusto(self.__repository)
        self.__consultar_centro_custo = ConsultarCentroCusto(self.__repository)
        self.__cc_api_controller = CentroCustoAPIController(core_module.get_auth_controller, 
                                                            self.__salvar_centro_custo,
                                                            self.__consultar_varios_centro_custo,
                                                            self.__alterar_centro_custo,
                                                            self.__consultar_centro_custo,
                                                           )
        RoutesCentroCustoAPIController(core_module.get_httpserver, core_module.get_auth_middleware, self.__cc_api_controller)