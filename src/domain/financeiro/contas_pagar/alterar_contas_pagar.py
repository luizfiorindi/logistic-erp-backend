from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository import ContasPagarRepository


class AlterarContasPagar:
    def __init__(self, repository:ContasPagarRepository) -> None:
        self.__repository = repository
    
    def execute(self, contas_pagar:ContasPagar, id_usuario:str) -> bool | str:
        validado = contas_pagar.validator()
        if isinstance(validado, str):
            return validado
        cons_contas_pagar = self.__repository.consultar(contas_pagar.id)
        if cons_contas_pagar is None:
            return "Conta não cadastrada"
        if cons_contas_pagar.data_pagamento is not None:
            return "Conta baixada, não pode ser alterada"
        if cons_contas_pagar.aprovado is True:
            return "Conta aprovada, não pode ser alterada"
        output = self.__repository.alterar(contas_pagar, id_usuario)
        if not output:
            return "Erro ao alterar conta"
        return True