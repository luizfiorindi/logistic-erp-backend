from src.domain.financeiro.contas_bancaria.conta_bancaria import ContaBancaria
from src.domain.financeiro.contas_bancaria.conta_bancaria_repository import ContaBancariaRepository


class AlterarContaBancaria:
    def __init__(self, repository:ContaBancariaRepository) -> None:
        self.__repository = repository

    def execute(self, conta_bancaria:ContaBancaria) -> bool | str:
        val_desc = conta_bancaria.valida_descricao()
        val_conta = conta_bancaria.valida_conta()
        if val_desc is not None:
            return val_desc
        if val_conta is not None:
            return val_conta
        valida_conta = self.__repository.consultar(conta_bancaria.id)
        if valida_conta is None:
            return "Conta bancária não cadastrada"
        output = self.__repository.alterar(conta_bancaria)
        if not output:
            return "Erro ao alterar conta bancária"
        return True