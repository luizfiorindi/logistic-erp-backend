from abc import ABC, abstractmethod

from src.domain.financeiro.bancos.banco import Banco


class BancoRepository(ABC):
    @abstractmethod
    def salvar(self, banco:Banco) -> bool:...

    @abstractmethod
    def alterar(self, banco:Banco) -> bool:...

    @abstractmethod
    def consultar(self, id:int) -> Banco | None:...

    @abstractmethod
    def consultar_varios(self) -> list[Banco] | None:...

    @abstractmethod
    def excluir(self, id:int) -> bool:...