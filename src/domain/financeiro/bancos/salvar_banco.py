from src.domain.financeiro.bancos.banco import Banco
from src.domain.financeiro.bancos.banco_repository import BancoRepository


class SalvarBanco:
    def __init__(self, repository:BancoRepository) -> None:
        self.__repository = repository

    def execute(self, banco:Banco) -> bool | str:
        validado = banco.valida_nome()
        if validado is not None:
            return validado
        retorno = self.__repository.salvar(banco)
        if retorno == False:
            return "Erro ao salvar banco"
        return True