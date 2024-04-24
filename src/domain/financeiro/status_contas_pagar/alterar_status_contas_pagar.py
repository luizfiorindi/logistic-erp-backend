from src.domain.financeiro.status_contas_pagar.status_contas_pagar import StatusContasPagar
from src.domain.financeiro.status_contas_pagar.status_contas_pagar_repository import StatusContasPagarRepository


class AlterarStatusContasPagar:
    def __init__(self, repository:StatusContasPagarRepository) -> None:
        self.__repository = repository

    def execute(self, status_cp:StatusContasPagar, id_usuario:str) -> str | bool:
        validado = status_cp.valida_descricao()
        if isinstance(validado, str):
            return validado
        cons_status_cp = self.__repository.consultar(status_cp.id, "")
        if cons_status_cp is None:
            return "Status contas a pagar não cadastrado"
        output = self.__repository.alterar(status_cp, id_usuario)
        if not output:
            return "Erro ao alterar status contas a pagar"
        return True
