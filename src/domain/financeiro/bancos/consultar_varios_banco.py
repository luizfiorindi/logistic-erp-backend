from src.domain.financeiro.bancos.banco import Banco
from src.domain.financeiro.bancos.banco_repository import BancoRepository


class ConsultarVariosBanco:
    def __init__(self, repository:BancoRepository) -> None:
        self.__repository = repository

    def execute(self) -> list[Banco] | str:
        retorno = self.__repository.consultar_varios()
        if retorno is None:
            return "Nenhum banco cadastrado"
        return retorno