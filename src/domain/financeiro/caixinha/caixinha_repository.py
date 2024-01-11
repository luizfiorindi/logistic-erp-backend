from abc import ABC, abstractmethod

from src.domain.financeiro.caixinha.caixinha import Caixinha


class CaixinhaRepository(ABC):
    @abstractmethod
    def salvar(self, caixinha:Caixinha) -> bool:...

    @abstractmethod
    def alterar(self, caixinha:Caixinha) -> bool:...

    @abstractmethod
    def excluir(self, id:int) -> bool:...

    @abstractmethod
    def consultar(self, id:int) -> Caixinha | None:...

    @abstractmethod
    def consultar_varios(self, id_categoria:int) -> list[Caixinha] | None:...
