from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato import TipoContrato
from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato_repository import TipoContratoRepository


class ConsultarVariosTipoContrato:
    def __init__(self, repository:TipoContratoRepository) -> None:
        self.__repository = repository

    def execute(self) -> list[TipoContrato] | str:
        output = self.__repository.consultar_varios()
        if output is None:
            return "Nenhum tipo de contrato cadastrado"
        return output