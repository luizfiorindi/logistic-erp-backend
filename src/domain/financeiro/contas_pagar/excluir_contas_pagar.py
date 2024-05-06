from src.domain.financeiro.contas_pagar.contas_pagar_repository import ContasPagarRepository


class ExcluirContasPagar:
    def __init__(self, repository:ContasPagarRepository) -> None:
        self.__repository = repository
    
    def execute(self, id:int) -> bool | str:
        cons_contas_pagar = self.__repository.consultar(id)
        if cons_contas_pagar is None:
            return "Conta não cadastrada"
        output = self.__repository.excluir(id)
        if cons_contas_pagar.data_pagamento is not None:
            return "Conta baixada, não pode ser excluída"
        if cons_contas_pagar.aprovado is True:
            return "Conta aprovada, não pode ser excluída"
        if not output:
            return "Erro ao excluir conta"
        return True
