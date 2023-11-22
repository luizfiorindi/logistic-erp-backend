from src.domain.financeiro.contas_bancaria.conta_bancaria import ContaBancaria
from src.domain.financeiro.contas_bancaria.conta_bancaria_repository import ContaBancariaRepository


class SalvarContaBancaria:
    def __init__(self, repository:ContaBancariaRepository) -> None:
        self.__repository = repository

    def execute(self, conta_bancaria:ContaBancaria) -> bool | str:
        val_desc = conta_bancaria.valida_descricao()
        val_conta = conta_bancaria.valida_conta()
        if val_desc is not None:
          return val_desc
        if val_conta is not None:
          return val_conta
        output = self.__repository.salvar(conta_bancaria)
        if not output:
           return "Erro ao salvar conta bancária"
        return True