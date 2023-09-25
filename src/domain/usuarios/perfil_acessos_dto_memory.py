from src.domain.usuarios.perfil_acessos import PerfilAcesso
from src.domain.usuarios.perfil_acessos_dto import PerfilAcessoDTO


class PerfilAcessoDTOMemory(PerfilAcessoDTO):
    def __init__(self, lista_perfil: list[PerfilAcesso]) -> None:
        self.lista_perfil = lista_perfil
        super().__init__()

    def set_perfil(self, perfil: PerfilAcesso, id_usuario_admin: str) -> bool | str:
        self.lista_perfil.append(perfil)
        return True

    def get_perfil(self, id: int) -> PerfilAcesso | None:
        for perfil in self.lista_perfil:
            if perfil.id == id:
                return perfil
        return None

    def get_perfil_all(self) -> list[PerfilAcesso] | None:
        if self.lista_perfil:
            return self.lista_perfil
        return None

    def update_perfil(self, perfil: PerfilAcesso, id_usuario_admin: str) -> bool | str:
        id = 0 if perfil.id is None else perfil.id
        perfil_atual = self.get_perfil(id)
        if perfil_atual is None:
            return "Perfil não econtrado"
        self.lista_perfil.remove(perfil_atual)
        self.lista_perfil.append(perfil)
        return True
