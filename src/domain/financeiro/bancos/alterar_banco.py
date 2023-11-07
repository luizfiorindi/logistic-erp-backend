from src.domain.financeiro.bancos.banco import Banco
from src.domain.financeiro.bancos.banco_repository import BancoRepository


class AlterarBanco:
    def __init__(self, repository:BancoRepository) -> None:
        self.__repository = repository

    def execute(self, banco:Banco) -> bool | str:
        id = banco.id
        output = self.__repository.consultar(id)
        if output is None:
            return "Banco não cadastrado"
        retorno = self.__repository.alterar(banco)
        if retorno == False:
            return "Erro ao alterar banco"
        return True