from src.domain.financeiro.status_contas_pagar.alterar_status_contas_pagar import AlterarStatusContasPagar
from src.domain.financeiro.status_contas_pagar.consultar_status_contas_pagar import ConsultarStatusContasPagar
from src.domain.financeiro.status_contas_pagar.consultar_varios_status_contas_pagar import ConsultarVariosStatusContasPagar
from src.domain.financeiro.status_contas_pagar.excluir_status_contas_pagar import ExcluirStatusContasPagar
from src.domain.financeiro.status_contas_pagar.salvar_status_contas_pagar import SalvarStatusContasPagar
from src.domain.financeiro.status_contas_pagar.status_contas_pagar_repository_database import StatusContasPagarRepositoryDataBase
from src.infra.api.application.controllers.financeiro.status_contas_pagar_api_controller import StatusContasPagarAPIController
from src.infra.api.application.routes.financeiro.routes_status_contas_pagar_api_controller import RoutesStatusContasPagarAPIController
from src.infra.api.modules.core_module import CoreModule


class StatusContasPagarModule:
    def __init__(self,
                 core_module:CoreModule
                ) -> None:
        repository = StatusContasPagarRepositoryDataBase(core_module.get_connection)
        salvar = SalvarStatusContasPagar(repository)
        alterar = AlterarStatusContasPagar(repository)
        excluir = ExcluirStatusContasPagar(repository)
        consultar = ConsultarStatusContasPagar(repository)
        consultar_varios = ConsultarVariosStatusContasPagar(repository)
        status_contas_pagar_controller = StatusContasPagarAPIController(core_module.get_auth_controller,
                                                                        salvar,
                                                                        alterar,
                                                                        excluir,
                                                                        consultar,
                                                                        consultar_varios
                                                                       )
        RoutesStatusContasPagarAPIController(core_module.get_httpserver,
                                             core_module.get_auth_middleware,
                                             status_contas_pagar_controller
                                            )