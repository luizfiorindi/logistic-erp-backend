from src.domain.gente_e_gestao.status_colaborador.status_colaborador import StatusColaborador
from src.domain.gente_e_gestao.status_colaborador.status_colaborador_repository import StatusColaboradorRepository


class ConsultarStatusColaborador:
    def __init__(self, repository:StatusColaboradorRepository) -> None:
        self.__repository = repository

    def execute(self, id:int, desc:str = "") -> StatusColaborador | str:
        output = self.__repository.consultar(id, desc)
        if output is None:
            return "Status colaborador não cadastrado"
        return output