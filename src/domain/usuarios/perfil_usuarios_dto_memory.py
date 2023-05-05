from src.domain.usuarios.perfil_usuarios_dto import PerfilUsuarioDTO

class PerfilUsuarioDTOMemory(PerfilUsuarioDTO):
    def __init__(self, lista_perfil_usuarios: list = []) -> None:
        self.lista_perfil_usuarios = lista_perfil_usuarios
        super().__init__()
    
    def add_usuario_perfil(self, id_usuario: str, id_perfil: int) -> bool | str:
        for perfil_usuario in self.lista_perfil_usuarios:
            if perfil_usuario["id_usuario"] == id_usuario and perfil_usuario["id_perfil"] == id_perfil:
                return "Perfil já adicionado para esse usuário"
        self.lista_perfil_usuarios.append({"id_usuario": id_usuario, "id_perfil": id_perfil})
        return True
    
    def get_usuario_perfil(self, id_usuario: str) -> list[dict] | None:
        lista_perfil_usuario = [
            perfil_usuario 
            for perfil_usuario in self.lista_perfil_usuarios 
            if perfil_usuario["id_usuario"] == id_usuario
        ]
        if not lista_perfil_usuario:
            return None
        return lista_perfil_usuario
    
    def delete_usuario_perfil(self, id_usuario: str, id_perfil: int) -> bool | str:
        perfil_usuario = self.get_usuario_perfil(id_usuario)
        if perfil_usuario is None or perfil_usuario.count({"id_usuario": id_usuario, "id_perfil": id_perfil}) == 0:
            return "Perfil não encontrado para esse usuário"
        self.lista_perfil_usuarios.remove({"id_usuario": id_usuario, "id_perfil": id_perfil})
        return True