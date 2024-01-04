from abc import ABC, abstractmethod

from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha import CategoriaCaixinha


class CategoriaCaixinhaRepository(ABC):

    @abstractmethod
    def salvar(self, categoria:CategoriaCaixinha) -> bool:...

    @abstractmethod
    def alterar(self, categoria:CategoriaCaixinha) -> bool:...

    @abstractmethod
    def excluir(self, id:int) -> bool:...

    @abstractmethod
    def consultar(self, id:int, desc:str = "") -> CategoriaCaixinha | None:...

    @abstractmethod
    def consultar_varios(self) -> list[CategoriaCaixinha] | None:...