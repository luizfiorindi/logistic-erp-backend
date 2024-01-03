from src.domain.financeiro.centro_custo.centro_custo import CentroCusto
from abc import ABC, abstractmethod

class CentroCustoRepository(ABC):
    @abstractmethod
    def salvar(self, centro_custo:CentroCusto) -> bool:...

    @abstractmethod
    def alterar(self, centro_custo:CentroCusto) -> bool:...

    @abstractmethod
    def excluir(self, centro_custo:CentroCusto) -> bool:...

    @abstractmethod
    def consultar(self, id:int) -> CentroCusto | None:...

    @abstractmethod
    def consultar_varios(self) -> list[CentroCusto] | None:...
