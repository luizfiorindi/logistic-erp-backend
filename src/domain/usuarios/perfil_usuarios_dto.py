from abc import ABC, abstractmethod


class PerfilUsuarioDTO(ABC):
    @abstractmethod
    def add_usuario_perfil(self, id_usuario: str, id_perfil: int) -> bool | str: ...

    @abstractmethod
    def get_usuario_perfil(self, id_usuario: str) -> list[dict] | None: ...

    @abstractmethod
    def delete_usuario_perfil(self, id_usuario: str, id_perfil: int) -> bool | str: ...