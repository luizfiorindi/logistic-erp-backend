from src.domain.financeiro.contas_pagar.alterar_contas_pagar import AlterarContasPagar
from src.domain.financeiro.contas_pagar.alterar_status_contas_pagar import AlterarStatusContasPagar
from src.domain.financeiro.contas_pagar.aprovar_contas_pagar import AprovarContasPagar
from src.domain.financeiro.contas_pagar.baixar_contas_pagar import BaixarContasPagar
from src.domain.financeiro.contas_pagar.cancelar_baixa_contas_pagar import CancelarBaixaContasPagar
from src.domain.financeiro.contas_pagar.consultar_contas_pagar import ConsultarContasPagar
from src.domain.financeiro.contas_pagar.consultar_varios_contas_pagar import ConsultarVariosContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository_database import ContasPagarRepositoryDataBase
from src.domain.financeiro.contas_pagar.excluir_contas_pagar import ExcluirContasPagar
from src.domain.financeiro.contas_pagar.lancar_contas_pagar import LancarContasPagar
from src.infra.api.application.controllers.financeiro.contas_pagar_api_controller import ContasPagarAPIController
from src.infra.api.application.routes.financeiro.routes_contas_pagar_api_controller import RoutesContasPagarAPIController
from src.infra.api.modules.core_module import CoreModule


class ContasPagarModule:
    def __init__(self, core_module:CoreModule) -> None:
        repository = ContasPagarRepositoryDataBase(core_module.get_connection)
        lancar = LancarContasPagar(repository)
        consultar_varios = ConsultarVariosContasPagar(repository)
        alterar = AlterarContasPagar(repository)
        excluir = ExcluirContasPagar(repository)
        consultar = ConsultarContasPagar(repository)
        alterar_status = AlterarStatusContasPagar(repository)
        aprovar = AprovarContasPagar(repository)
        baixar = BaixarContasPagar(repository)
        cancelar_baixa = CancelarBaixaContasPagar(repository)
        controller = ContasPagarAPIController(core_module.get_auth_controller,
                                              lancar,
                                              consultar_varios,
                                              alterar,
                                              excluir,
                                              consultar,
                                              alterar_status,
                                              aprovar,
                                              baixar,
                                              cancelar_baixa
                                             )
        RoutesContasPagarAPIController(core_module.get_auth_middleware, 
                                       core_module.get_httpserver,
                                       controller
                                      )
