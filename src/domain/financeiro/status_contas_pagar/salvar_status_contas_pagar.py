from src.domain.financeiro.status_contas_pagar.status_contas_pagar import StatusContasPagar
from src.domain.financeiro.status_contas_pagar.status_contas_pagar_repository import StatusContasPagarRepository


class SalvarStatusContasPagar:
    def __init__(self, repository:StatusContasPagarRepository) -> None:
        self.__repository = repository

    def execute(self, status_cp:StatusContasPagar, id_usuario:str) -> str | bool:
        validado = status_cp.valida_descricao()
        if isinstance(validado, str):
            return validado
        output = self.__repository.salvar(status_cp, id_usuario)
        if not output:
            return "Erro ao salvar status contas a pagar"
        return True

