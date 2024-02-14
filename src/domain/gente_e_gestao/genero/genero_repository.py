from abc import ABC, abstractmethod

from src.domain.gente_e_gestao.genero.genero import Genero


class GeneroRepository(ABC):
    @abstractmethod
    def salvar(self, genero:Genero, id_usuario:str) -> bool:...

    @abstractmethod
    def alterar(self, genero:Genero, id_usuario:str) -> bool:...

    @abstractmethod
    def excluir(self, id:int) -> bool:...

    @abstractmethod
    def consultar(self, id:int, descricao:str = "") -> Genero | None:...

    @abstractmethod
    def consultar_varios(self) -> list[Genero] | None:...
