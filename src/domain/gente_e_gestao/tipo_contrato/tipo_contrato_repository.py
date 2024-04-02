from abc import ABC, abstractmethod

from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato import TipoContrato


class TipoContratoRepository(ABC):
    @abstractmethod
    def salvar(self, tipo_contrato:TipoContrato, id_usuario:str) -> bool:...

    @abstractmethod
    def alterar(self, tipo_contrato:TipoContrato, id_usuario:str) -> bool:...

    @abstractmethod
    def excluir(self, id:int) -> bool:...

    @abstractmethod
    def consultar(self, id:int, desc:str = "") -> TipoContrato | None:...

    @abstractmethod
    def consultar_varios(self) -> list[TipoContrato] | None:...