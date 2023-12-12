from src.domain.financeiro.plano_contas.alterar_plano_contas import ALterarPlanoContas
from src.domain.financeiro.plano_contas.consultar_plano_contas import ConsultarPlanoContas
from src.domain.financeiro.plano_contas.consultar_varios_plano_contas import ConsultarVariosPlanoContas
from src.domain.financeiro.plano_contas.plano_contas_repository_database import PlanoContasRepositoryDataBase
from src.domain.financeiro.plano_contas.salvar_plano_contas import SalvarPlanoContas
from src.infra.api.application.controllers.financeiro.plano_contas_api_controller import PlanoContasAPIController
from src.infra.api.application.routes.financeiro.routes_plano_contas_api_controller import RoutesPlanoContasAPIController
from src.infra.api.modules.core_module import CoreModule


class PlanoContasModule:
    def __init__(self, core_module:CoreModule) -> None:
        self.__repository = PlanoContasRepositoryDataBase(core_module.get_connection)
        self.__salvar_plano_contas = SalvarPlanoContas(self.__repository)
        self.__consultar_varios_plano_contas = ConsultarVariosPlanoContas(self.__repository)
        self.__consultar_plano_contas = ConsultarPlanoContas(self.__repository)
        self.__alterar_plano_contas = ALterarPlanoContas(self.__repository)
        self.__plano_contas_api_controller = PlanoContasAPIController(core_module.get_auth_controller,
                                                                      self.__salvar_plano_contas,
                                                                      self.__consultar_varios_plano_contas,
                                                                      self.__consultar_plano_contas,
                                                                      self.__alterar_plano_contas,
                                                                     )                                                                      
        RoutesPlanoContasAPIController(core_module.get_httpserver, 
                                       core_module.get_auth_middleware, 
                                       self.__plano_contas_api_controller
                                      )