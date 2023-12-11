from src.domain.financeiro.plano_contas.plano_contas import PlanoContas
from src.domain.financeiro.plano_contas.plano_contas_repository import PlanoContasRepository


class ConsultarPlanoContas:
    def __init__(self, repository:PlanoContasRepository) -> None:
        self.__repository = repository

    def execute(self, id:int) -> PlanoContas | str:
        output = self.__repository.consultar(id)
        if output is None:
            return "Plano de contas não cadastrado"
        return output