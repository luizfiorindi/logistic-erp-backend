from src.domain.gente_e_gestao.status_colaborador.alterar_status_colaborador import AlterarStatusColaborador
from src.domain.gente_e_gestao.status_colaborador.consultar_status_colaborador import ConsultarStatusColaborador
from src.domain.gente_e_gestao.status_colaborador.consultar_varios_status_colaborador import ConsultarVariosStatusColaborador
from src.domain.gente_e_gestao.status_colaborador.excluir_status_colaborador import ExcluirStatusColaborador
from src.domain.gente_e_gestao.status_colaborador.salvar_status_colaborador import SalvarStatusColaborador
from src.domain.gente_e_gestao.status_colaborador.status_colaborador_repository_database import StatusColaboradorRepositoryDatabase
from src.infra.api.application.controllers.gente_e_gestao.status_colaborador_api_controller import StatusColaboradorAPIController
from src.infra.api.application.routes.gente_e_gestao.routes_status_colaborador_api_controller import RoutesStatusColaboradorAPIController
from src.infra.api.modules.core_module import CoreModule


class StatusColaboradorModule:
    def __init__(self, core_module:CoreModule) -> None:
        repository = StatusColaboradorRepositoryDatabase(core_module.get_connection)
        salvar = SalvarStatusColaborador(repository)
        consultar = ConsultarStatusColaborador(repository)
        alterar = AlterarStatusColaborador(repository)
        excluir = ExcluirStatusColaborador(repository)
        consultar_varios = ConsultarVariosStatusColaborador(repository)
        status_colaborador_controller = StatusColaboradorAPIController(core_module.get_auth_controller, 
                                                                       salvar, 
                                                                       consultar,
                                                                       alterar,
                                                                       excluir,
                                                                       consultar_varios
                                                                      )
        RoutesStatusColaboradorAPIController(core_module.get_auth_middleware, 
                                             core_module.get_httpserver,
                                             status_colaborador_controller
                                            )