from abc import ABC, abstractmethod

from src.domain.financeiro.plano_contas.plano_contas import PlanoContas

class PlanoContasRepository(ABC):
    @abstractmethod
    def salvar(self, planoContas:PlanoContas) -> bool:...

    @abstractmethod
    def alterar(self, plano_contas:PlanoContas) -> bool:...

    @abstractmethod
    def excluir(self, id:int) -> bool:...

    @abstractmethod
    def consultar(self, id:int) -> PlanoContas | None:...

    @abstractmethod
    def consultar_varios(self) -> list[PlanoContas] | None:...