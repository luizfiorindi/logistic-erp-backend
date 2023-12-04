from src.domain.financeiro.centro_custo.centro_custo import CentroCusto
from src.domain.financeiro.centro_custo.centro_custo_repository import CentroCustoRepository


class ConsultarVariosCentroCusto:
    def __init__(self, repository:CentroCustoRepository) -> None:
        self.__repository = repository

    def execute(self) -> list[CentroCusto] | str:
        output = self.__repository.consultar_varios()
        if output is None:
            return "Nenhum centro de custo cadastrado"
        return output
