from src.domain.gente_e_gestao.genero.genero import Genero
from src.domain.gente_e_gestao.genero.genero_repository import GeneroRepository


class ConsultarGenero:
    def __init__(self, repository:GeneroRepository) -> None:
        self.__repository = repository

    def execute(self, id:int, desc:str = "") -> Genero | str:
        output = self.__repository.consultar(id, desc)
        if output is None:
            return "Gênero não cadastrado"
        return output