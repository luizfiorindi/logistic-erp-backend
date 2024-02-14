from src.domain.gente_e_gestao.genero.genero import Genero
from src.domain.gente_e_gestao.genero.genero_repository import GeneroRepository


class ConsultarVariosGenero:
    def __init__(self, repository:GeneroRepository) -> None:
        self.__repository = repository

    def execute(self) -> list[Genero] | str:
        output = self.__repository.consultar_varios()
        if output is None:
            return "Nenhum gênero cadastrado"
        return output