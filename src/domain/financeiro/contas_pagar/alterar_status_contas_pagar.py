from src.domain.financeiro.contas_pagar.contas_pagar_repository import ContasPagarRepository


class AlterarStatusContasPagar:
    def __init__(self, repository:ContasPagarRepository) -> None:
        self.__repository = repository

    def execute(self, id:int, id_status:int, id_usuario:str) -> bool | str:
        cons_contas_pagar = self.__repository.consultar(id)
        if cons_contas_pagar is None:
            return "Conta não cadastrada"
        if cons_contas_pagar.data_pagamento is not None:
            return "Conta baixada, não pode ser alterada"
        output = self.__repository.alterar_status(id, id_status, id_usuario)
        if not output:
            return "Erro ao alterar status da conta"
        return True