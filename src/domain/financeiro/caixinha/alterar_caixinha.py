from src.domain.financeiro.caixinha.caixinha import Caixinha
from src.domain.financeiro.caixinha.caixinha_repository import CaixinhaRepository


class AlterarCaixinha:
    def __init__(self, repository:CaixinhaRepository) -> None:
        self.__repository = repository

    def execute(self, caixinha:Caixinha) -> str | bool:
        validado = caixinha.validar_dados()
        if validado is not None:
            return validado
        cons_caixinha = self.__repository.consultar(caixinha.id)
        if cons_caixinha is None:
            return "Lançamento não encontrado"
        output = self.__repository.alterar(caixinha)
        if not output:
            return "Erro ao alterar caixinha"
        return output