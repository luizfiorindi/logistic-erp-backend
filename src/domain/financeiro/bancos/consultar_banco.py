from src.domain.financeiro.bancos.banco import Banco
from src.domain.financeiro.bancos.banco_repository import BancoRepository


class ConsultarBanco:
    def __init__(self, repository:BancoRepository) -> None:
        self.__repository = repository
    
    def execute(self, id: int) -> Banco | str:
        retorno = self.__repository.consultar(id)
        if retorno is None:
            return "Banco não encontrado"
        return retorno