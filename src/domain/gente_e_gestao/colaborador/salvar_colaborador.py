from src.domain.gente_e_gestao.colaborador.colaborador import Colaborador
from src.domain.gente_e_gestao.colaborador.colaborador_repository import ColaboradorRepository


class SalvarColaborador:
    def __init__(self, repository:ColaboradorRepository) -> None:
        self.__repository = repository

    def execute(self, colaborador:Colaborador, id_usuario:str) -> str | bool:
        validado = colaborador.validator()
        if validado is not None:
            return validado
        cons_colaborador = self.__repository.consultar_varios(cpf=colaborador.cpf)
        if cons_colaborador is not None:
            return "CPF já cadastrado para outro colaborador"
        output = self.__repository.salvar(colaborador, id_usuario)
        if not output:
            return "Erro ao salvar colaborador"
        return True