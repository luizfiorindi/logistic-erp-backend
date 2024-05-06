from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository import ContasPagarRepository, FiltrosContasPagar


class ConsultarVariosContasPagar:
    def __init__(self, repository:ContasPagarRepository) -> None:
        self.__repository = repository
    
    def execute(self, filtros:FiltrosContasPagar) -> list[ContasPagar] | str:
        output = self.__repository.consultar_varios(filtros)
        if output is None:
            return "Nenhuma conta cadastrada"
        return output
