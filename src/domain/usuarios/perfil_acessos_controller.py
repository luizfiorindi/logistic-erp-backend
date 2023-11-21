from src.domain.usuarios.perfil_acessos import PerfilAcesso
from src.domain.usuarios.perfil_acessos_dto import PerfilAcessoDTO


class PerfilAcessoController:
    def __init__(self, perfil_acesso_dto: PerfilAcessoDTO) -> None:
        self.perfil_acesso_dto = perfil_acesso_dto

    def salvar(self, perfil: PerfilAcesso, id_usuario_admin: str = "") -> bool | str:
        if len(perfil.acessos) == 0:
            return "Acessos inválidos"
        return self.perfil_acesso_dto.set_perfil(perfil, id_usuario_admin)

    def consultar(self, id: int) -> PerfilAcesso | None:
        return self.perfil_acesso_dto.get_perfil(id)

    def consultar_todos(self) -> list[PerfilAcesso] | None:
        return self.perfil_acesso_dto.get_perfil_all()

    def alterar(self, perfil: PerfilAcesso, id_usuario_admin: str = "") -> bool | str:
        if perfil.id is None:
            return "Id não informado"
        if self.consultar(perfil.id) is None:
            return "Perfil não econtrado"
        return self.perfil_acesso_dto.update_perfil(perfil, id_usuario_admin)
