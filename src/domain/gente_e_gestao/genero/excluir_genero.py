from src.domain.gente_e_gestao.genero.genero_repository import GeneroRepository


class ExcluirGenero:
    def __init__(self, repository:GeneroRepository) -> None:
        self.__repository = repository
    
    def execute(self, id:int) -> str | bool:
        consulta_genero = self.__repository.consultar(id)
        if consulta_genero is None:
            return "Gênero não cadastrado"
        output = self.__repository.excluir(id)
        if not output:
            return "Gênero não pode ser excluído"
        return output