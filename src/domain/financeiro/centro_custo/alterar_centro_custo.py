from src.domain.financeiro.centro_custo.centro_custo import CentroCusto
from src.domain.financeiro.centro_custo.centro_custo_repository import CentroCustoRepository


class AlterarCentroCusto:
    def __init__(self, repository:CentroCustoRepository) -> None:
        self.__repository = repository

    def execute(self, centro_custo:CentroCusto) -> bool | str:
        cc = self.__repository.consultar(centro_custo.id)
        if cc is None:
            return "Centro de custo não cadastrado"
        validado = centro_custo.valida_descricao()
        if isinstance(validado, str):
            return validado
        output = self.__repository.alterar(centro_custo)
        if not output:
            return "Erro ao alterar centro de custo"
        return True
        