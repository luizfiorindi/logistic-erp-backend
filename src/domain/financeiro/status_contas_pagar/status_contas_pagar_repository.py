from abc import ABC, abstractmethod

from src.domain.financeiro.status_contas_pagar.status_contas_pagar import StatusContasPagar


class StatusContasPagarRepository(ABC):
    @abstractmethod
    def salvar(self, status_cp:StatusContasPagar, id_usuario:str) -> bool:...

    @abstractmethod
    def alterar(self, status_cp:StatusContasPagar, id_usuario:str) -> bool:...

    @abstractmethod
    def excluir(self, id:int) -> bool:...

    @abstractmethod
    def consultar(self, id:int, descricao:str) -> StatusContasPagar | None:...

    @abstractmethod
    def consultar_varios(self) -> list[StatusContasPagar] | None:...
