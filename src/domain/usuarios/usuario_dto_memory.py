from src.domain.usuarios.usuarios_dto import UsuarioDTO
from src.domain.usuarios.usuarios import Usuario


class UsuarioDTOMemory(UsuarioDTO):
    def __init__(self, lista_usuarios: list[dict]) -> None:
        self.lista_usuarios = lista_usuarios
        super().__init__()

    def get_usuario(self, id_usuario: str) -> dict | None:
        for us in self.lista_usuarios:
            if us["id"] == id_usuario:
                return us
        return None

    def set_usuario(self, usuario: Usuario) -> bool | str:
        if self.get_usuario(usuario.id) is not None:
                return "Usuário já existe"
        self.lista_usuarios.append({
            "id": usuario.id,
            "nome": usuario.nome,
            "email": usuario.email,
            "senha": usuario.senha,
            "altera_senha": usuario.altera_senha,
            "ponto_padrao": usuario.ponto_padrao,
            "ativo": usuario.ativo,
            "separador": usuario.separador,
            "conferente": usuario.conferente,
            "data_altera_senha": usuario.data_altera_senha

        })
        return True
    
    def delete_usuario(self, id_usuario: str) -> bool | str:
        us = self.get_usuario(id_usuario)
        if us is not None:
            self.lista_usuarios.remove(us)
            return True
        return "Usuário não pode ser excluido ou inexistente"

    def update_usuario(self, usuario: Usuario) -> bool | str:
        us = self.get_usuario(usuario.id)
        if us is not None:
            self.lista_usuarios.remove(us)
            us.update({
                "nome": usuario.nome,
                "email": usuario.email,
                "senha": usuario.senha,
                "altera_senha": usuario.altera_senha,
                "ponto_padrao": usuario.ponto_padrao,
                "ativo": usuario.ativo,
                "separador": usuario.separador,
                "conferente": usuario.conferente,
                "data_altera_senha": usuario.data_altera_senha
            })
            self.lista_usuarios.append(us)
            return True
        return "Usuário não encontrado"