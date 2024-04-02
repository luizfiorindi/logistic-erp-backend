from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato import TipoContrato
from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato_repository import TipoContratoRepository


class ConsultarTipoContrato:
    def __init__(self, repository:TipoContratoRepository) -> None:
        self.__repository = repository
    
    def execute(self, id:int, desc:str = "") -> TipoContrato | str:
        output = self.__repository.consultar(id, desc)
        if output is None:
            return "Tipo de contrato não cadastrado"
        return output
