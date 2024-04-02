from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato import TipoContrato
from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato_repository import TipoContratoRepository


class AlterarTipoContrato:
    def __init__(self, repository:TipoContratoRepository) -> None:
        self.__repository = repository

    def execute(self, tipo_contrato:TipoContrato, id_usuario:str) -> bool | str:
        validado = tipo_contrato.valida_descricao()
        if validado is not None:
            return validado
        cons_tc = self.__repository.consultar(tipo_contrato.id)
        if cons_tc is None:
            return "Tipo de contrato não cadastrado"
        output = self.__repository.alterar(tipo_contrato, id_usuario)
        if not output:
            return "Erro ao alterar tipo de contrato"
        return output