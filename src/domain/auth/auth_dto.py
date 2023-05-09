from abc import ABC, abstractmethod


class AuthDTO(ABC):
    @abstractmethod
    def valida_login(self, id_usuario: str, senha: str) -> dict:...