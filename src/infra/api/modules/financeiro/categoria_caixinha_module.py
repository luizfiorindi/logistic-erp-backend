from src.domain.financeiro.caixinha.categoria_caixinha.alterar_categoria_caixinha import AlterarCategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository_database import CategoriaCaixinhaRepositoryDataBase
from src.domain.financeiro.caixinha.categoria_caixinha.consultar_categoria_caixinha import ConsultarCategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.consultar_varios_categoria_caixinha import ConsultarVariosCategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.salvar_categoria_caixinha import SalvarCategoriaCaixinha
from src.infra.api.application.controllers.financeiro.categoria_caixinha_api_controller import CategoriaCaixinhaAPIController
from src.infra.api.application.routes.financeiro.routes_categoria_caixinha_api_controller import RoutesCategoriaCaixinhaAPIController
from src.infra.api.modules.core_module import CoreModule


class CategoriaCaixinhaModule:
    def __init__(self, core_module:CoreModule) -> None:
        self.__repository = CategoriaCaixinhaRepositoryDataBase(core_module.get_connection)
        self.__salvar_categoria = SalvarCategoriaCaixinha(self.__repository)
        self.__alterar_categoria = AlterarCategoriaCaixinha(self.__repository)
        self.__consultar_categoria = ConsultarCategoriaCaixinha(self.__repository)
        self.__consultar_varios_categoria = ConsultarVariosCategoriaCaixinha(self.__repository)
        self.__categoria_Controller = CategoriaCaixinhaAPIController(core_module.get_auth_controller, 
                                                                     self.__salvar_categoria, 
                                                                     self.__alterar_categoria, 
                                                                     self.__consultar_categoria,
                                                                     self.__consultar_varios_categoria
                                                                    )
        RoutesCategoriaCaixinhaAPIController(core_module.get_httpserver, core_module.get_auth_middleware, self.__categoria_Controller)