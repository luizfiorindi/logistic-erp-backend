from src.domain.usuarios.usuarios import Usuario
from src.domain.usuarios.usuarios_dto import UsuarioDTO
from src.domain.assets.assets import valida_email

class UsuarioController:
    def __init__(self, usuario_dto: UsuarioDTO) -> None:
        self.usuario_dto = usuario_dto

    def salvar(self, usuario: Usuario, id_usuario_admin: str = "") -> bool | str:
        valida_usuario = self.validar_dados(usuario)
        if not valida_usuario == True:
            return valida_usuario
        if self.consultar(usuario.id) is not None:
            return "Usuário já existe"
        set_usuario = self.usuario_dto.set_usuario(usuario, id_usuario_admin)
        if not set_usuario == True:
            return set_usuario
        return True
    
    def validar_dados(self, usuario: Usuario) -> bool | str:
        if usuario.id == "":
            return "ID do usuário inválido"
        if usuario.nome == "":
            return "NOME do usuário inválido"
        if not valida_email(usuario.email):
            return "Email do usuário inválido"
        return True
    
    def consultar(self, id_usuario: str) -> Usuario | None:
        usuario = self.usuario_dto.get_usuario(id_usuario)
        if usuario is None:
            return None
        return usuario

    def excluir(self, id_usuario: str) -> bool | str:
        if self.consultar(id_usuario) is None:
            return "Usuário não pode ser excluido ou inexistente"
        return self.usuario_dto.delete_usuario(id_usuario)
    
    def alterar(self, usuario: Usuario, id_usuario_admin: str = "") -> bool | str:
        if self.consultar(usuario.id) is None:
            return "Usuário não encontrado"
        return self.usuario_dto.update_usuario(usuario, id_usuario_admin)
    
    def altera_senha(self, id_usuario: str, nova_senha: str) -> bool | str:
        return self.usuario_dto.update_senha(id_usuario, nova_senha)
    
    def consultar_usuarios(self) -> list[Usuario] | None:
        usuarios = self.usuario_dto.get_usuarios()
        return usuarios