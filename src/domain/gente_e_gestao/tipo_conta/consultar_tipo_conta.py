from src.domain.gente_e_gestao.tipo_conta.tipo_conta import TipoConta
from src.domain.gente_e_gestao.tipo_conta.tipo_conta_repository import TipoContaRepository


class ConsultarTipoConta:
    def __init__(self,repository:TipoContaRepository) -> None:
        self.__repository = repository
    
    def execute(self, id:int, desc:str = "") -> TipoConta | str:
        output = self.__repository.consultar(id, desc)
        if output is None:
            return "Tipo de conta não cadastrado"
        return output
