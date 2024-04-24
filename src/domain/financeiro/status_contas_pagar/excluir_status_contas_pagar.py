from src.domain.financeiro.status_contas_pagar.status_contas_pagar_repository import StatusContasPagarRepository


class ExcluirStatusContasPagar:
    def __init__(self, repository:StatusContasPagarRepository) -> None:
        self.__repository = repository

    def execute(self, id:int) -> str | bool:
        cons_status_cp = self.__repository.consultar(id, "")
        if cons_status_cp is None:
            return "Status contas a pagar não cadastrado"
        output = self.__repository.excluir(id)
        if not output:
            return "Erro ao excluir status contas a pagar"
        return True
