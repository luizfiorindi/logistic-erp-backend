from src.domain.gente_e_gestao.genero.genero import Genero
from src.domain.gente_e_gestao.genero.genero_repository import GeneroRepository


class SalvarGenero:
    def __init__(self, repository:GeneroRepository) -> None:
        self.__repository = repository

    def execute(self, genero:Genero, id_usuario:str) -> str | bool:
        validado = genero.valida_descricao()
        if validado is not None:
            return validado
        output = self.__repository.salvar(genero, id_usuario)
        if not output:
            return "Erro ao salvar gênero"
        return output
        