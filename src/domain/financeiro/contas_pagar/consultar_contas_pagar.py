from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository import ContasPagarRepository


class ConsultarContasPagar:
    def __init__(self, repository:ContasPagarRepository) -> None:
        self.__repository = repository
    
    def execute(self, id:int) -> ContasPagar | str:
        output = self.__repository.consultar(id)
        if output is None:
            return "Conta não cadastrada"
        return output