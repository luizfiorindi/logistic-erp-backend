from src.domain.auth.auth_controller import AuthController
from src.domain.usuarios.perfil_acessos_controller import PerfilAcessoController
from src.domain.usuarios.perfil_usuarios_controller import PerfilUsuarioController
from src.infra.api.application.acessos.perfil_usuario_api_acessos import PerfilUsuarioAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class PerfilUsuarioAPIController:
    def __init__(self, perfil_usuario_controller: PerfilUsuarioController, auth_controller: AuthController, perfil_acessos_controller: PerfilAcessoController) -> None:
        self.perfil_usuario_controller = perfil_usuario_controller
        self.perfil_usuario_acessos = PerfilUsuarioAPIAcessos(auth_controller)
        self.perfil_acessos_controller = perfil_acessos_controller

    def adicionar(self, http_request: HttpRequest):
        data:dict = http_request.data
        if self.perfil_usuario_acessos.adicionar(data["id_sub"]) is False:
            return {"msg": "Acesso não autorizado"}, 403
        id_usuario = data.get("id_usuario")
        id_perfil = data.get("id_perfil")
        if id_usuario is None or id_perfil is None:
            return {"msg": "Parâmetros incorretos"}, 415
        retorno = self.perfil_usuario_controller.adicionar(id_usuario, id_perfil)
        if retorno is not True:
            return {"msg": retorno}, 400
        return {"msg": "Perfil adicionado com sucesso"}

    def consultar(self, http_request: HttpRequest):
        data:dict = http_request.data
        if self.perfil_usuario_acessos.consultar(data["id_sub"]) is False:
            return {"msg": "Acesso não autorizado"}, 403
        id_usuario = data.get("id_usuario")
        if id_usuario is None:
            return {"msg": "Parâmetros incorretos"}, 415
        retorno = self.perfil_usuario_controller.consultar(id_usuario)
        if retorno is None:
            return {"msg": "Dados não encontrados"}, 404
        usuario_perfis = []
        for perfil in retorno:
            perfil_acesso = self.perfil_acessos_controller.consultar(perfil["id_perfil"])
            desc_perfil = '' if perfil_acesso is None else perfil_acesso.nome
            usuario_perfis.append({
                "id": perfil["id_perfil"], 
                "nome": desc_perfil
            })
        return {"id_usuario": id_usuario, "perfis_usuario": usuario_perfis}
        
    def remover(self, http_request: HttpRequest):
        data:dict = http_request.data
        if self.perfil_usuario_acessos.remover(data["id_sub"]) is False:
            return {"msg": "Acesso não autorizado"}, 403
        id_usuario = data.get("id_usuario")
        id_perfil = data.get("id_perfil")
        if id_usuario is None or id_perfil is None:
            return {"msg": "Parâmetros incorretos"}, 415
        retorno = self.perfil_usuario_controller.remover(id_usuario, id_perfil)
        if retorno is not True:
            return {"msg": retorno}, 400
        return {"msg": "Perfil removido com sucesso"}