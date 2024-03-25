from src.domain.gente_e_gestao.tipo_salario.alterar_tipo_salario import AlterarTipoSalario
from src.domain.gente_e_gestao.tipo_salario.consultar_tipo_salario import ConsultarTipoSalario
from src.domain.gente_e_gestao.tipo_salario.consultar_varios_tipo_salario import ConsultarVariosTipoSalario
from src.domain.gente_e_gestao.tipo_salario.excluir_tipo_salario import ExcluirTipoSalario
from src.domain.gente_e_gestao.tipo_salario.salvar_tipo_salario import SalvarTipoSalario
from src.domain.gente_e_gestao.tipo_salario.tipo_salario_repository_database import TipoSalarioRepositoryDataBase
from src.infra.api.application.controllers.gente_e_gestao.tipo_salario_api_controller import TipoSalarioAPIController
from src.infra.api.application.routes.gente_e_gestao.routes_tipo_salario_api_controller import RoutesTipoSalarioAPIController
from src.infra.api.modules.core_module import CoreModule


class TipoSalarioModule:
    def __init__(self, core_module:CoreModule) -> None:
        repository = TipoSalarioRepositoryDataBase(core_module.get_connection)
        salvar = SalvarTipoSalario(repository)
        consultar = ConsultarTipoSalario(repository)
        alterar = AlterarTipoSalario(repository)
        excluir = ExcluirTipoSalario(repository)
        consultar_varios = ConsultarVariosTipoSalario(repository)
        tipo_salario_controller = TipoSalarioAPIController(core_module.get_auth_controller,
                                                           salvar,
                                                           consultar,
                                                           alterar,
                                                           excluir,
                                                           consultar_varios
                                                          )
        RoutesTipoSalarioAPIController(core_module.get_auth_middleware, 
                                       core_module.get_httpserver,
                                       tipo_salario_controller
                                      )