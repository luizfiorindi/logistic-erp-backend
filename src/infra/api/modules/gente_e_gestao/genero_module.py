from src.domain.gente_e_gestao.genero.alterar_genero import AlterarGenero
from src.domain.gente_e_gestao.genero.consultar_genero import ConsultarGenero
from src.domain.gente_e_gestao.genero.consultar_varios_genero import ConsultarVariosGenero
from src.domain.gente_e_gestao.genero.excluir_genero import ExcluirGenero
from src.domain.gente_e_gestao.genero.genero_repository_database import GeneroRepositoryDataBase
from src.domain.gente_e_gestao.genero.salvar_genero import SalvarGenero
from src.infra.api.application.controllers.gente_e_gestao.genero_api_controller import GeneroAPIController
from src.infra.api.application.routes.gente_e_gestao.routes_genero_api_controller import RoutesGeneroAPIController
from src.infra.api.modules.core_module import CoreModule


class GeneroModule:
    def __init__(self, core_module:CoreModule) -> None:
        self.repository = GeneroRepositoryDataBase(core_module.get_connection)
        self.salvar = SalvarGenero(self.repository)
        self.excluir = ExcluirGenero(self.repository)
        self.consultar = ConsultarGenero(self.repository)
        self.consultar_varios = ConsultarVariosGenero(self.repository)
        self.alterar = AlterarGenero(self.repository)
        self.genero_api_controller = GeneroAPIController(core_module.get_auth_controller,
                                                         self.salvar,
                                                         self.excluir,
                                                         self.consultar,
                                                         self.consultar_varios,
                                                         self.alterar
                                                        )
        RoutesGeneroAPIController(core_module.get_auth_middleware, 
                                  core_module.get_httpserver,
                                  self.genero_api_controller
                                 )