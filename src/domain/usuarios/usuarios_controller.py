from src.domain.usuarios.usuarios import Usuario
from src.domain.usuarios.usuarios_dto import UsuarioDTO

class UsuarioController:
    def __init__(self, usuario_dto: UsuarioDTO) -> None:
        self.usuario_dto = usuario_dto

    def salvar(self, usuario: Usuario) -> bool | str:
        valida_usuario = self.validar_dados(usuario)
        if not valida_usuario == True:
            return valida_usuario
        if self.consultar(usuario.id) is not None:
            return "Usuário já existe"
        set_usuario = self.usuario_dto.set_usuario(usuario)
        if not set_usuario == True:
            return set_usuario
        return True
    
    def validar_dados(self, usuario: Usuario) -> bool | str:
        if usuario.id == "":
            return "ID do usuário inválido"
        if usuario.nome == "":
            return "NOME do usuário inválido"
        return True
    
    def consultar(self, id_usuario: str) -> Usuario | None:
        dados = self.usuario_dto.get_usuario(id_usuario)
        if dados is None:
            return None
        return Usuario(
                dados["id"], 
                dados["nome"], 
                dados["email"], "", 
                dados["altera_senha"], 
                dados["ponto_padrao"], 
                dados["ativo"], 
                dados["separador"], 
                dados["conferente"], 
                dados["data_altera_senha"]
            )

    def excluir(self, id_usuario: str) -> bool | str:
        if self.consultar(id_usuario) is None:
            return "Usuário não pode ser excluido ou inexistente"
        return self.usuario_dto.delete_usuario(id_usuario)
    
    def alterar(self, usuario: Usuario) -> bool | str:
        if self.consultar(usuario.id) is None:
            return "Usuário não encontrado"
        return self.usuario_dto.update_usuario(usuario)