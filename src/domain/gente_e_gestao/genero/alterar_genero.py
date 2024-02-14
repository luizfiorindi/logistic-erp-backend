from src.domain.gente_e_gestao.genero.genero import Genero
from src.domain.gente_e_gestao.genero.genero_repository import GeneroRepository


class AlterarGenero:
    def __init__(self, repository:GeneroRepository) -> None:
        self.__repository = repository
    
    def execute(self, genero:Genero, id_usuario:str) -> str | bool:
        validado = genero.valida_descricao()
        if validado is not None:
            return validado
        cons_genero = self.__repository.consultar(genero.id)
        if cons_genero is None:
            return "Gênero não cadastrado"
        output = self.__repository.alterar(genero, id_usuario)
        if not output:
            return "Erro ao alterar gênero"
        return output

