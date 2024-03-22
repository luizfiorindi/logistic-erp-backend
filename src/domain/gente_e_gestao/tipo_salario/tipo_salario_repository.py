from abc import ABC, abstractmethod

from src.domain.gente_e_gestao.tipo_salario.tipo_salario import TipoSalario


class TipoSalarioRepository(ABC):
    @abstractmethod
    def salvar(self, tipo_salario:TipoSalario, id_usuario:str) -> bool:...

    @abstractmethod
    def alterar(self, tipo_salario:TipoSalario, id_usuario:str) -> bool:...

    @abstractmethod
    def excluir(self, id:int) -> bool:...

    @abstractmethod
    def consultar(self, id:int, desc:str = '') -> TipoSalario | None:...

    @abstractmethod
    def consultar_varios(self) -> list[TipoSalario] | None:...
