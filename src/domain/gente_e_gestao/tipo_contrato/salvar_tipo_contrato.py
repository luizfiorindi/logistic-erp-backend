from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato import TipoContrato
from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato_repository import TipoContratoRepository


class SalvarTipoContrato:
    def __init__(self, repository:TipoContratoRepository) -> None:
        self.__repository = repository
    
    def execute(self, tipo_contrato:TipoContrato, id_usuario:str) -> str | bool:
       validado = tipo_contrato.valida_descricao()
       if validado is not None:
           return validado
       output = self.__repository.salvar(tipo_contrato, id_usuario)
       if not output:
           return "Erro ao salvar tipo de contrato"
       return output