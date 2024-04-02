from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato_repository import TipoContratoRepository


class ExcluirTipoContrato:
    def __init__(self, repository:TipoContratoRepository) -> None:
        self.__repository = repository
    
    def execute(self, id:int) -> str | bool:
        cons_tc = self.__repository.consultar(id)
        if cons_tc is None:
            return "Tipo de contrato não cadastrado"
        output = self.__repository.excluir(id)
        if not output:
            return "Erro ao excluir tipo de contrato"
        return output
    