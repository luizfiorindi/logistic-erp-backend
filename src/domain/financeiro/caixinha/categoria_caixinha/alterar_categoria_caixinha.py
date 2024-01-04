from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha import CategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository import CategoriaCaixinhaRepository


class AlterarCategoriaCaixinha:
    def __init__(self, repository:CategoriaCaixinhaRepository) -> None:
        self.__repository = repository

    def execute(self, categoria:CategoriaCaixinha) -> str | bool:
        validado = categoria.valida_descricao()
        if validado is not None:
            return validado
        output_categoria = self.__repository.consultar(id=categoria.id)
        if output_categoria is None:
            return "Categoria não cadastrada"
        output = self.__repository.alterar(categoria)
        if not output:
            return "Erro ao alterar categoria"
        return output