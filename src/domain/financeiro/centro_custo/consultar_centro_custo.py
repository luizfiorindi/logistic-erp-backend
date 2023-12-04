from src.domain.financeiro.centro_custo.centro_custo import CentroCusto
from src.domain.financeiro.centro_custo.centro_custo_repository import CentroCustoRepository


class ConsultarCentroCusto:
    def __init__(self, repository:CentroCustoRepository) -> None:
        self.__repository = repository

    def execute(self, id:int) -> CentroCusto | str:
        output = self.__repository.consultar(id)
        if output is None:
            return "Centro de custo não cadastrado"
        return output