from abc import ABC, abstractmethod

from src.domain.gente_e_gestao.colaborador.colaborador import Colaborador


class ColaboradorRepository(ABC):
    @abstractmethod
    def salvar(self, colaborador:Colaborador, id_usuario:str) -> bool:...

    @abstractmethod
    def alterar(self, colaborador:Colaborador, id_usuario:str) -> bool:...

    @abstractmethod
    def excluir(self, id:int) -> bool:...

    @abstractmethod
    def consultar(self, id:int) -> Colaborador | None:...

    @abstractmethod
    def consultar_varios(self, cpf:str | None = None, nome:str | None = None, id_status:int | None = None) -> list[Colaborador] | None:...