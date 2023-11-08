from src.domain.financeiro.bancos.alterar_banco import AlterarBanco
from src.domain.financeiro.bancos.banco_repository_database import BancoRepositoryDataBase
from src.domain.financeiro.bancos.consultar_banco import ConsultarBanco
from src.domain.financeiro.bancos.consultar_varios_banco import ConsultarVariosBanco
from src.domain.financeiro.bancos.salvar_banco import SalvarBanco
from src.infra.api.application.controllers.financeiro.bancos_api_controller import BancoApiController
from src.infra.api.application.routes.financeiro.routes_bancos_api_controller import RoutesBancoAPIController
from src.infra.api.modules.core_module import CoreModule


class FinanceiroModule:
    def __init__(self, core_module: CoreModule) -> None:
        self.__connection = core_module.get_connection
        self.__httpserver = core_module.get_httpserver
        self.__auth_middleware = core_module.get_auth_middleware
        self.__auth_controller = core_module.get_auth_controller
        self.__banco_repository = BancoRepositoryDataBase(self.__connection)
        self.__salvar_banco = SalvarBanco(self.__banco_repository)
        self.__alterar_banco = AlterarBanco(self.__banco_repository)
        self.__consultar_banco = ConsultarBanco(self.__banco_repository)
        self.__consultar_varios_banco = ConsultarVariosBanco(self.__banco_repository)
        self.__banco_api_controller = BancoApiController(self.__auth_controller, 
                                                         self.__salvar_banco, 
                                                         self.__alterar_banco, 
                                                         self.__consultar_banco, 
                                                         self.__consultar_varios_banco
                                                         )
        self.__set_routes()

    def __set_routes(self):
        RoutesBancoAPIController(self.__httpserver, self.__auth_middleware, self.__banco_api_controller)