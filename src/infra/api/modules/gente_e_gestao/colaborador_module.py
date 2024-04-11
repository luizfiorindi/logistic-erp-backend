from src.domain.gente_e_gestao.colaborador.alterar_colaborador import AlterarColaborador
from src.domain.gente_e_gestao.colaborador.colaborador_repository_database import ColaboradorRepositoryDataBase
from src.domain.gente_e_gestao.colaborador.consultar_colaborador import ConsultarColaborador
from src.domain.gente_e_gestao.colaborador.consultar_varios_colaborador import ConsultarVariosColaborador
from src.domain.gente_e_gestao.colaborador.salvar_colaborador import SalvarColaborador
from src.infra.api.application.controllers.gente_e_gestao.colaborador_api_controller import ColaboradorAPIController
from src.infra.api.application.routes.gente_e_gestao.routes_colaborador_api_controller import RoutesColaboradorAPIController
from src.infra.api.modules.core_module import CoreModule


class ColaboradorModule:
    def __init__(self, core_module:CoreModule) -> None:
        repository = ColaboradorRepositoryDataBase(core_module.get_connection)
        salvar = SalvarColaborador(repository)
        alterar = AlterarColaborador(repository)
        consultar = ConsultarColaborador(repository)
        consultar_varios = ConsultarVariosColaborador(repository)
        colaborador_controller = ColaboradorAPIController(core_module.get_auth_controller, 
                                                          salvar,
                                                          alterar,
                                                          consultar,
                                                          consultar_varios
                                                         )
        RoutesColaboradorAPIController(core_module.get_auth_middleware, 
                                       core_module.get_httpserver,
                                       colaborador_controller
                                      )