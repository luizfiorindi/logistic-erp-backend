from src.domain.financeiro.status_contas_pagar.status_contas_pagar import StatusContasPagar
from src.domain.financeiro.status_contas_pagar.status_contas_pagar_repository import StatusContasPagarRepository


class ConsultarVariosStatusContasPagar:
    def __init__(self, repository:StatusContasPagarRepository) -> None:
        self.__repository = repository
    
    def execute(self) -> str | list[StatusContasPagar]:
        output = self.__repository.consultar_varios()
        if output is None:
            return "Nenhum status contas a pagar cadastrado"
        return output
