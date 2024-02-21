from src.domain.gente_e_gestao.tipo_conta.alterar_tipo_conta import AlterarTipoConta
from src.domain.gente_e_gestao.tipo_conta.consultar_tipo_conta import ConsultarTipoConta
from src.domain.gente_e_gestao.tipo_conta.consultar_varios_tipo_conta import ConsultarVariosTipoConta
from src.domain.gente_e_gestao.tipo_conta.excluir_tipo_conta import ExcluirTipoConta
from src.domain.gente_e_gestao.tipo_conta.salvar_tipo_conta import SalvarTipoConta
from src.domain.gente_e_gestao.tipo_conta.tipo_conta_repository_database import TipoContaRepositoryDataBase
from src.infra.api.application.controllers.gente_e_gestao.tipo_conta_api_controller import TipoContaAPIController
from src.infra.api.application.routes.gente_e_gestao.routes_tipo_conta_api_controller import RoutesTipoContaAPIController
from src.infra.api.modules.core_module import CoreModule


class TipoContaModule:
    def __init__(self, core_module:CoreModule) -> None:
        repository = TipoContaRepositoryDataBase(core_module.get_connection)
        salvar_tipo_conta = SalvarTipoConta(repository)
        consultar_tipo_conta = ConsultarTipoConta(repository)
        alterar_tipo_conta = AlterarTipoConta(repository)
        excluir_tipo_conta = ExcluirTipoConta(repository)
        consultar_varios_tipo_conta = ConsultarVariosTipoConta(repository)
        tipo_conta_controller = TipoContaAPIController(core_module.get_auth_controller, 
                                                       salvar_tipo_conta, 
                                                       consultar_tipo_conta,
                                                       alterar_tipo_conta,
                                                       excluir_tipo_conta,
                                                       consultar_varios_tipo_conta
                                                      )
        RoutesTipoContaAPIController(core_module.get_auth_middleware, 
                                     core_module.get_httpserver, 
                                     tipo_conta_controller
                                    )