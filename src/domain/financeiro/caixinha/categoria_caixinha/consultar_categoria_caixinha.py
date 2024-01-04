from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha import CategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository import CategoriaCaixinhaRepository


class ConsultarCategoriaCaixinha:
    def __init__(self, repository:CategoriaCaixinhaRepository) -> None:
        self.__repository = repository

    def execute(self, id:int = -1, desc:str = "") -> CategoriaCaixinha | str:
        if id < 1 and desc == "":
            return "Informe um parâmetro para consulta"
        output = self.__repository.consultar(id, desc)
        if output is None:
            return "Categoria não encontrada"
        return output