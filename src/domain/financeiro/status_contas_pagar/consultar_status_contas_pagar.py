from src.domain.financeiro.status_contas_pagar.status_contas_pagar import StatusContasPagar
from src.domain.financeiro.status_contas_pagar.status_contas_pagar_repository import StatusContasPagarRepository


class ConsultarStatusContasPagar:
    def __init__(self, repository:StatusContasPagarRepository) -> None:
        self.__repository = repository
    
    def execute(self, id:int, descricao:str = "") -> str | StatusContasPagar:
        output = self.__repository.consultar(id, descricao)
        if output is None:
            return "Status contas a pagar não cadastrado"
        return output
