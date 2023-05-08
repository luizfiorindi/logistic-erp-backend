from src.domain.usuarios.perfil_usuarios_dto import PerfilUsuarioDTO

class PerfilUsuarioController:
    def __init__(self, perfil_usuario_dto: PerfilUsuarioDTO) -> None:
        self.perfil_usuario_dto = perfil_usuario_dto

    def adicionar(self, id_usuario: str, id_perfil: int) -> bool | str:
        perfil_usuario = self.consultar(id_usuario)
        if perfil_usuario is not None:
            for perfil in perfil_usuario:
                if perfil["id_perfil"] == id_perfil:
                    return "Perfil já adicionado para esse usuário"
        return self.perfil_usuario_dto.add_usuario_perfil(id_usuario, id_perfil)
    
    def consultar(self, id_usuario: str) -> list[dict] | None:
        return self.perfil_usuario_dto.get_usuario_perfil(id_usuario)
    
    def remover(self, id_usuario: str, id_perfil: int) -> bool | str:
        perfil_usuario = self.consultar(id_usuario)
        if perfil_usuario is None or perfil_usuario.count({"id_usuario": id_usuario, "id_perfil": id_perfil}) == 0:
            return "Perfil não encontrado para esse usuário"
        return self.perfil_usuario_dto.delete_usuario_perfil(id_usuario, id_perfil)
