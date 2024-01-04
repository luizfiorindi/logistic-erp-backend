from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha import CategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository import CategoriaCaixinhaRepository


class ConsultarVariosCategoriaCaixinha:
    def __init__(self, repository:CategoriaCaixinhaRepository) -> None:
        self.__repository = repository
    
    def execute(self) -> list[CategoriaCaixinha] | str:
        output = self.__repository.consultar_varios()
        if output is None:
            return "Nenhuma categoria cadastrada"
        return output
    