from abc import ABC, abstractmethod
from src.domain.usuarios.perfil_acessos import PerfilAcesso

class PerfilAcessoDTO(ABC):
    @abstractmethod
    def get_perfil(self, id: int) -> PerfilAcesso | None:...

    @abstractmethod
    def set_perfil(self, perfil: PerfilAcesso, id_usuario_admin: str) -> bool | str:...

    @abstractmethod
    def get_perfil_all(self) -> list[PerfilAcesso] | None:...

    @abstractmethod
    def update_perfil(self, perfil: PerfilAcesso, id_usuario_admin: str) -> bool | str:...

    