from src.domain.financeiro.contas_pagar.contas_pagar_repository import ContasPagarRepository


class CancelarBaixaContasPagar:
    def __init__(self, repository:ContasPagarRepository) -> None:
        self.__repository = repository

    def execute(self, id:int, id_usuario:str) -> bool | str:
        cons_contas_pagar = self.__repository.consultar(id)
        if cons_contas_pagar is None:
            return "Conta não cadastrada"
        if cons_contas_pagar.data_pagamento is None:
            return "Conta não baixada"
        output = self.__repository.cancelar_baixa(id, id_usuario)
        if not output:
            return "Erro ao cancelar baixa da conta"
        return True