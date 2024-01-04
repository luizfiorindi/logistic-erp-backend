from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha import CategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository import CategoriaCaixinhaRepository


class SalvarCategoriaCaixinha:
    def __init__(self, repository:CategoriaCaixinhaRepository) -> None:
        self.__repository = repository

    def execute(self, categoria:CategoriaCaixinha) -> str | bool:
        validado = categoria.valida_descricao()
        if validado is not None:
            return validado
        output = self.__repository.salvar(categoria)
        if not output:
            return "Erro ao salvar categoria"
        return output
