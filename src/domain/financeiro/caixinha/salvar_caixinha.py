from src.domain.financeiro.caixinha.caixinha import Caixinha
from src.domain.financeiro.caixinha.caixinha_repository import CaixinhaRepository


class SalvarCaixinha:
    def __init__(self, repository:CaixinhaRepository) -> None:
        self.__repository = repository

    def execute(self, caixinha:Caixinha) -> bool | str:
        validado = caixinha.validar_dados()
        if validado is not None:
            return validado
        output = self.__repository.salvar(caixinha)
        if not output:
            return "Erro ao salvar caixinha"
        return output