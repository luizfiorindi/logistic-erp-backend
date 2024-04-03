from src.domain.gente_e_gestao.tipo_contrato.alterar_tipo_contrato import AlterarTipoContrato
from src.domain.gente_e_gestao.tipo_contrato.consultar_tipo_contrato import ConsultarTipoContrato
from src.domain.gente_e_gestao.tipo_contrato.consultar_varios_tipo_contrato import ConsultarVariosTipoContrato
from src.domain.gente_e_gestao.tipo_contrato.excluir_tipo_contrato import ExcluirTipoContrato
from src.domain.gente_e_gestao.tipo_contrato.salvar_tipo_contrato import SalvarTipoContrato
from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato_repository_database import TipoContratoRepositoryDataBase
from src.infra.api.application.controllers.gente_e_gestao.tipo_contrato_api_controller import TipoContratoAPIController
from src.infra.api.application.routes.gente_e_gestao.routes_tipo_contrato_api_controller import RoutesTipoContratoAPIController
from src.infra.api.modules.core_module import CoreModule


class TipoContratoModule:
    def __init__(self, core_module:CoreModule) -> None:
        repository = TipoContratoRepositoryDataBase(core_module.get_connection)
        salvar = SalvarTipoContrato(repository)
        consultar = ConsultarTipoContrato(repository)
        alterar = AlterarTipoContrato(repository)
        excluir = ExcluirTipoContrato(repository)
        consultar_varios = ConsultarVariosTipoContrato(repository)
        tc_controller = TipoContratoAPIController(core_module.get_auth_controller, 
                                                  salvar,
                                                  consultar,
                                                  alterar,
                                                  excluir,
                                                  consultar_varios
                                                 )
        RoutesTipoContratoAPIController(core_module.get_auth_middleware, 
                                        core_module.get_httpserver, 
                                        tc_controller
                                       )
