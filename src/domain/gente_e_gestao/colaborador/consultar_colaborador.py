from src.domain.gente_e_gestao.colaborador.colaborador import Colaborador
from src.domain.gente_e_gestao.colaborador.colaborador_repository import ColaboradorRepository


class ConsultarColaborador:
    def __init__(self, repository:ColaboradorRepository) -> None:
        self.__repository = repository

    def execute(self, id:int) -> Colaborador | str:
        output = self.__repository.consultar(id)
        if output is None:
            return "Colaborador não cadastrado"
        return output