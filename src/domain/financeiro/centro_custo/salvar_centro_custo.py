from src.domain.financeiro.centro_custo.centro_custo import CentroCusto
from src.domain.financeiro.centro_custo.centro_custo_repository import CentroCustoRepository


class SalvarCentroCusto:
    def __init__(self, repository:CentroCustoRepository) -> None:
        self.__repository = repository

    def execute(self, centro_custo:CentroCusto) -> bool | str:
        validado = centro_custo.valida_descricao()
        if validado is not None:
            return validado
        output = self.__repository.salvar(centro_custo)
        if output is not True:
            return "Erro ao salvar centro de custo"
        return True