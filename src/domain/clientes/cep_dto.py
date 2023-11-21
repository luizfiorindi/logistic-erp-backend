from abc import ABC, abstractmethod
from src.domain.clientes.cep import Cep


class CepDTO(ABC):
    @abstractmethod
    def get_cep(self, cep: str) -> list[Cep] | None: ...

#    @abstractmethod
#    def set_cep(self, cep: str) -> bool | str: ...

#    @abstractmethod
#    def update_cep(self, cep: str) -> bool | str: ...

#    @abstractmethod
#    def delete_cep(self, cep: str) -> bool | str: ...
