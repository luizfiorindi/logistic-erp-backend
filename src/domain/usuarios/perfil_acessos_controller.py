from src.domain.usuarios.perfil_acessos import PerfilAcesso
from src.domain.usuarios.perfil_acessos_dto import PerfilAcessoDTO

class PerfilAcessoController:
    def __init__(self, perfil_acesso_dto: PerfilAcessoDTO) -> None:
        self.perfil_acesso_dto = perfil_acesso_dto

    def salvar(self, perfil: PerfilAcesso):
        return self.perfil_acesso_dto.set_perfil(perfil)
    
    def consultar(self, id: int):
        return self.perfil_acesso_dto.get_perfil(id)
    
    def consultar_todos(self):
        return self.perfil_acesso_dto.get_perfil_all()
    
    def alterar(self, perfil: PerfilAcesso) -> bool | str:
        return self.perfil_acesso_dto.update_perfil(perfil)