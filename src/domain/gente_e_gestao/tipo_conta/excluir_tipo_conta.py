from src.domain.gente_e_gestao.tipo_conta.tipo_conta_repository import TipoContaRepository


class ExcluirTipoConta:
    def __init__(self, repository:TipoContaRepository) -> None:
        self.__repository = repository

    def execute(self, id:int) -> bool | str:
        cons_tipo_conta = self.__repository.consultar(id)
        if cons_tipo_conta is None:
            return "Tipo de conta não cadastrado"
        output = self.__repository.excluir(id)
        if not output:
            return "Erro ao excluir tipo de conta"
        return output