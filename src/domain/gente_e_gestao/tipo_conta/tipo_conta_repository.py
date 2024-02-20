from abc import ABC, abstractmethod
from src.domain.gente_e_gestao.tipo_conta.tipo_conta import TipoConta


class TipoContaRepository(ABC):
    @abstractmethod
    def salvar(self, tipo_conta:TipoConta, id_usuario:str) -> bool:...

    @abstractmethod
    def alterar(self, tipo_conta:TipoConta, id_usuario:str) -> bool:...

    @abstractmethod
    def excluir(self, id:int) -> bool:...

    @abstractmethod
    def consultar(self, id:int, desc:str = "") -> TipoConta | None:...

    @abstractmethod
    def consultar_varios(self) -> list[TipoConta] | None:...