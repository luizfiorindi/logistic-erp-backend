from src.domain.financeiro.contas_pagar.contas_pagar_repository import ContasPagarRepository


class AprovarContasPagar:
    def __init__(self, repository:ContasPagarRepository) -> None:
        self.__repository = repository
    
    def execute(self, id:int, aprovado:bool, id_usuario:str) -> bool | str:
        cons_contas_pagar = self.__repository.consultar(id)
        if cons_contas_pagar is None:
            return "Conta não cadastrada"
        if cons_contas_pagar.data_pagamento is not None:
            return "Conta baixada, não pode ser alterada"
        output = self.__repository.aprovar(id, aprovado, id_usuario)
        if not output:
            return "Erro ao aprovar conta"
        return True
