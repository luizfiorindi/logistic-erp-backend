from src.domain.gente_e_gestao.tipo_conta.tipo_conta import TipoConta
from src.domain.gente_e_gestao.tipo_conta.tipo_conta_repository import TipoContaRepository


class ConsultarVariosTipoConta:
    def __init__(self, repository:TipoContaRepository) -> None:
        self.__repository = repository
    
    def execute(self) -> list[TipoConta] | str:
        output = self.__repository.consultar_varios()
        if output is None:
            return "Nenhum tipo de conta cadastrado"
        return output