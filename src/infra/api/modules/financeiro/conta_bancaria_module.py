from src.domain.financeiro.contas_bancaria.alterar_conta_bancaria import AlterarContaBancaria
from src.domain.financeiro.contas_bancaria.consultar_conta_bancaria import ConsultarContaBancaria
from src.domain.financeiro.contas_bancaria.consultar_varios_conta_bancaria import ConsultarVariosContaBancaria
from src.domain.financeiro.contas_bancaria.conta_bancaria_repository_database import ContaBancariaRepositoryDataBase
from src.domain.financeiro.contas_bancaria.salvar_conta_bancaria import SalvarContaBancaria
from src.infra.api.application.controllers.financeiro.contas_bancaria_api_controller import ContaBancariaAPIController
from src.infra.api.application.routes.financeiro.routes_conta_bancaria_api_controller import RoutesContaBancariaAPIController
from src.infra.api.modules.core_module import CoreModule


class ContaBancariaModule:
    def __init__(self, core_module: CoreModule) -> None:
        self.__core_module = core_module
        self.__conta_bancaria_repository = ContaBancariaRepositoryDataBase(core_module.get_connection)
        self.__salvar_conta_bancaria = SalvarContaBancaria(self.__conta_bancaria_repository)
        self.__alterar_conta_bancaria = AlterarContaBancaria(self.__conta_bancaria_repository)
        self.__consultar_conta_bancaria = ConsultarContaBancaria(self.__conta_bancaria_repository)
        self.__consultar_varios_conta_bancaria = ConsultarVariosContaBancaria(self.__conta_bancaria_repository)
        self.__conta_bancaria_api_controller = ContaBancariaAPIController(core_module.get_auth_controller, 
                                                                          self.__salvar_conta_bancaria, 
                                                                          self.__alterar_conta_bancaria, 
                                                                          self.__consultar_conta_bancaria, 
                                                                          self.__consultar_varios_conta_bancaria
                                                                         )
        RoutesContaBancariaAPIController(self.__core_module.get_httpserver
                                         , self.__core_module.get_auth_middleware
                                         , self.__conta_bancaria_api_controller
                                        )