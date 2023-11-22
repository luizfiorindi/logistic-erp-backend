from src.domain.financeiro.contas_bancaria.conta_bancaria import ContaBancaria
from src.domain.financeiro.contas_bancaria.conta_bancaria_repository import ContaBancariaRepository


class ConsultarContaBancaria:
    def __init__(self, repository:ContaBancariaRepository) -> None:
        self.__repository = repository

    def execute(self, id:int) -> ContaBancaria | str:
        output = self.__repository.consultar(id)
        if output is None:
            return "Conta bancária não cadastrada"
        return output