from abc import ABC, abstractmethod
from src.domain.usuarios.usuarios import Usuario

class UsuarioDTO(ABC):
    @abstractmethod
    def get_usuario(self, id_usuario: str) -> Usuario | None:...

    @abstractmethod
    def set_usuario(self, usuario: Usuario) -> bool | str:...

    @abstractmethod
    def delete_usuario(self, id_usuario: str) -> bool | str:...

    @abstractmethod
    def update_usuario(self, usuario: Usuario) -> bool | str:...