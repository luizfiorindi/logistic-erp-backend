from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository import ContasPagarRepository


class LancarContasPagar:
    def __init__(self, repository:ContasPagarRepository) -> None:
        self.__repository = repository

    def execute(self, contas_pagar:ContasPagar, id_usuario:str) -> bool | str:
        validado = contas_pagar.validator()
        if isinstance(validado, str):
            return validado
        output = self.__repository.lancar(contas_pagar, id_usuario)
        if not output:
            return "Erro ao tentar lançar conta"
        return True