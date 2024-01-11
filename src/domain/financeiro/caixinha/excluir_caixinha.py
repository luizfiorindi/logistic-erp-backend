from src.domain.financeiro.caixinha.caixinha_repository import CaixinhaRepository
from datetime import datetime, timedelta


class ExcluirCaixinha:
    def __init__(self, repository:CaixinhaRepository) -> None:
        self.__repository = repository

    def execute(self, id:int, id_usuario:str, data_atual:datetime) -> bool | str:
        caixinha = self.__repository.consultar(id)
        if caixinha is None:
            return "Lançamento não encontrado"
        if id_usuario.upper() != caixinha.id_usuario.upper():
            return "Lançamento não pode ser excluído"
        data = caixinha.data_db if caixinha.data_db is not None else data_atual
        data_diff = data_atual - data
        if data_diff.days > 0:
            return "Lançamento não pode ser excluído"
        output = self.__repository.excluir(id)
        if not output:
            return "Erro ao excluir lançamento"
        return output