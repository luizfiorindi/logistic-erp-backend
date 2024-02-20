from src.domain.gente_e_gestao.tipo_conta.tipo_conta import TipoConta
from src.domain.gente_e_gestao.tipo_conta.tipo_conta_repository import TipoContaRepository


class SalvarTipoConta:
    def __init__(self, repository:TipoContaRepository) -> None:
        self.__repository = repository

    def execute(self, tipo_conta:TipoConta, id_usuario:str) -> bool | str:
        validado = tipo_conta.valida_descricao()
        if validado is not None:
            return validado
        output = self.__repository.salvar(tipo_conta, id_usuario)
        if not output:
            return "Erro ao salvar tipo de conta"
        return output
