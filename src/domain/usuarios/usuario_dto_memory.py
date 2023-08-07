from src.domain.usuarios.usuarios_dto import UsuarioDTO
from src.domain.usuarios.usuarios import Usuario


class UsuarioDTOMemory(UsuarioDTO):
    def __init__(self, lista_usuarios: list[Usuario]) -> None:
        self.lista_usuarios = lista_usuarios
        super().__init__()

    def get_usuario(self, id_usuario: str) -> Usuario| None:
        for us in self.lista_usuarios:
            if us.id == id_usuario:
                return us
        return None

    def set_usuario(self, usuario: Usuario, id_usuario_admin: str) -> bool | str:
        if self.get_usuario(usuario.id) is not None:
                return "Usuário já existe"
        self.lista_usuarios.append(usuario)
        return True
    
    def delete_usuario(self, id_usuario: str) -> bool | str:
        us = self.get_usuario(id_usuario)
        if us is not None:
            self.lista_usuarios.remove(us)
            return True
        return "Usuário não pode ser excluido ou inexistente"

    def update_usuario(self, usuario: Usuario, id_usuario_admin: str) -> bool | str:
        us = self.get_usuario(usuario.id)
        if us is not None:
            self.lista_usuarios.remove(us)
            us.nome = usuario.nome
            us.email = usuario.email
            us.senha = usuario.senha
            us.altera_senha = usuario.altera_senha
            us.ponto_padrao = usuario.ponto_padrao
            us.ativo = usuario.ativo
            us.separador = usuario.separador,
            us.conferente = usuario.conferente
            us.data_altera_senha = usuario.data_altera_senha
            self.lista_usuarios.append(us)
            return True
        return "Usuário não encontrado"
    
    def update_senha(self, id_usuario: str, nova_senha: str) -> bool | str:
        usuario = self.get_usuario(id_usuario)
        if usuario is None:
            return "Usuário não encontrado"
        usuario.senha = nova_senha
        return self.update_usuario(usuario, "")

    def get_usuarios(self) -> list[Usuario] | None:
        return None