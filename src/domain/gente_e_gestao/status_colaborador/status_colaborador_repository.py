from abc import ABC, abstractmethod
from src.domain.gente_e_gestao.status_colaborador.status_colaborador import StatusColaborador


class StatusColaboradorRepository(ABC):
    @abstractmethod
    def salvar(self, status_colaborador:StatusColaborador, id_usuario:str) -> bool:...

    @abstractmethod
    def alterar(self, status_colaborador:StatusColaborador, id_usuario:str) -> bool:...

    @abstractmethod
    def excluir(self, id:int) -> bool:...

    @abstractmethod
    def consultar(self, id:int, desc:str = "") -> StatusColaborador | None:...

    @abstractmethod
    def consultar_varios(self) -> list[StatusColaborador] | None:...
