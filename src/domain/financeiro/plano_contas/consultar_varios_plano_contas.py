from src.domain.financeiro.plano_contas.plano_contas import PlanoContas
from src.domain.financeiro.plano_contas.plano_contas_repository import PlanoContasRepository


class ConsultarVariosPlanoContas:
    def __init__(self, repository:PlanoContasRepository) -> None:
        self.__repository = repository

    def execute(self) -> list[PlanoContas] | str:
        output = self.__repository.consultar_varios()
        if output is None:
            return "Nenhum plano de contas cadastrado"
        return output