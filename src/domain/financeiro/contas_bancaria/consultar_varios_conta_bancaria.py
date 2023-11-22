from src.domain.financeiro.contas_bancaria.conta_bancaria import ContaBancaria
from src.domain.financeiro.contas_bancaria.conta_bancaria_repository import ContaBancariaRepository


class ConsultarVariosContaBancaria:
    def __init__(self, repository:ContaBancariaRepository) -> None:
        self.__repository =repository
    
    def execute(self) -> list[ContaBancaria] | str:
        output = self.__repository.consultar_varios()
        if output is None:
            return "Nenhuma conta bancária cadastrada"
        return output