from src.domain.gente_e_gestao.status_colaborador.status_colaborador import StatusColaborador
from src.domain.gente_e_gestao.status_colaborador.status_colaborador_repository import StatusColaboradorRepository


class ConsultarVariosStatusColaborador:
    def __init__(self, repository:StatusColaboradorRepository) -> None:
        self.__repository = repository

    def execute(self) -> list[StatusColaborador] | str:
        output = self.__repository.consultar_varios()
        if output is None:
            return "Nenhum status colaborador cadastrado"
        return output