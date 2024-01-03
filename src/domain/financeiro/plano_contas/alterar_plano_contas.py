from src.domain.financeiro.plano_contas.plano_contas import PlanoContas
from src.domain.financeiro.plano_contas.plano_contas_repository import PlanoContasRepository


class ALterarPlanoContas:
    def __init__(self, repository:PlanoContasRepository) -> None:
        self.__repository = repository

    def execute(self, plano_contas:PlanoContas) -> bool | str:
        validado = plano_contas.valida_descricao()
        if isinstance(validado, str):
            return validado
        output = self.__repository.consultar(plano_contas.id)
        if output is None:
            return "Plano de contas não cadastrado"
        output2 = self.__repository.alterar(plano_contas)
        if not output2:
            return "Erro ao alterar plano de contas"
        return output2