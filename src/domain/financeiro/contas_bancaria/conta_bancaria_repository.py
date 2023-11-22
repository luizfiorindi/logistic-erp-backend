from abc import ABC, abstractmethod
from src.domain.financeiro.contas_bancaria.conta_bancaria import ContaBancaria


class ContaBancariaRepository(ABC):
    @abstractmethod
    def salvar(self, conta_bancaria:ContaBancaria) -> bool:...

    @abstractmethod
    def alterar(self, conta_bancaria:ContaBancaria) -> bool:...

    @abstractmethod
    def excluir(self, id:int) -> bool:...

    @abstractmethod
    def consultar(self, id:int) -> ContaBancaria | None:...

    @abstractmethod
    def consultar_varios(self) -> list[ContaBancaria] | None:...