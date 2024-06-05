from abc import ABC, abstractmethod
from src.domain.clientes.cep import Cep


class CepRepository(ABC):
    @abstractmethod
    def consultar_cep(self, cep: str) -> Cep | None: ...

    @abstractmethod
    def incluir_cep(self, dados_cep: Cep) -> bool | str: ...

    @abstractmethod
    def atualizar_cep(self, dados_cep: Cep) -> bool | str: ...

    @abstractmethod
    def consultar_cep_correios(self, cep: str) -> Cep | None: ...
