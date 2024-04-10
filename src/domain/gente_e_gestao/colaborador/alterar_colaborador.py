from src.domain.gente_e_gestao.colaborador.colaborador import Colaborador
from src.domain.gente_e_gestao.colaborador.colaborador_repository import ColaboradorRepository


class AlterarColaborador:
    def __init__(self, repository:ColaboradorRepository) -> None:
        self.__repository = repository

    def execute(self, colaborador:Colaborador, id_usuario:str) -> str | bool:
        validado = colaborador.validator()
        if validado is not None:
            return validado
        cons_colaborador = self.__repository.consultar(colaborador.id)
        if cons_colaborador is None:
            return "Colaborador não cadastrado"
        output = self.__repository.alterar(colaborador, id_usuario)
        if not output:
            return "Erro ao alterar colaborador"
        return True