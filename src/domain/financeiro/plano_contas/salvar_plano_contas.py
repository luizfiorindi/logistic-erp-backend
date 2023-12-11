from src.domain.financeiro.plano_contas.plano_contas import PlanoContas
from src.domain.financeiro.plano_contas.plano_contas_repository import PlanoContasRepository


class SalvarPlanoContas:
    def __init__(self, repository:PlanoContasRepository) -> None:
        self.__repository = repository

    def execute(self, planoContas:PlanoContas) -> bool | str:
        validado = planoContas.valida_descricao()
        if isinstance(validado,str):
            return validado
        output = self.__repository.salvar(planoContas)
        if not output:
            return "Erro ao salvar plano de contas"
        return output

        