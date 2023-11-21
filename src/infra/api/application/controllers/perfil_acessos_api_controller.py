from src.domain.auth.auth_controller import AuthController
from src.domain.usuarios.perfil_acessos import PerfilAcesso
from src.domain.usuarios.perfil_acessos_controller import PerfilAcessoController
from src.infra.api.application.acessos.perfil_api_acessos import PerfilAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class PerfilAcessosAPIController:
    def __init__(self, perfil_acessos_controller: PerfilAcessoController, auth_controller: AuthController) -> None:
        self.perfil_acessos_controller = perfil_acessos_controller
        self.perfil_acessos = PerfilAPIAcessos(auth_controller)

    def salvar(self, http_request:HttpRequest):
        data:dict = http_request.data
        if self.perfil_acessos.salvar(data["id_sub"]) is False:
            return {"msg": "Acesso não autorizado"}, 403
        nome = data.get("nome")
        acessos = data.get("acessos")
        ativo = bool(data.get("ativo"))
        if nome is None or acessos is None:
            return {"msg": "Parâmetros incorretos"}, 415
        perfil_acesso = PerfilAcesso(nome=nome, acessos=acessos, ativo=ativo)
        retorno = self.perfil_acessos_controller.salvar(perfil=perfil_acesso, id_usuario_admin=data["id_sub"])
        if retorno is not True:
            return {"msg": retorno}, 400
        return {"msg": "Perfil salvo com sucesso"}

    def consultar(self, http_request:HttpRequest):
        data:dict = http_request.data
        if self.perfil_acessos.consultar(data["id_sub"]) is False:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        if id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        retorno = self.perfil_acessos_controller.consultar(id)
        if retorno is None:
            return {"msg": "Perfil não encontrado"}, 404
        return {
            "id": retorno.id,
            "nome": retorno.nome,
            "ativo": retorno.ativo,
            "acessos": retorno.acessos
        }
    
    def consultar_varios(self, http_request:HttpRequest):
        data:dict = http_request.data
        if self.perfil_acessos.consultar_varios(data["id_sub"]) is False:
            return {"msg": "Acesso não autorizado"}, 403
        retorno = self.perfil_acessos_controller.consultar_todos()
        if retorno is None:
            return {"msg": "Nenhum perfil encontrado"}, 404
        perfis = []
        for perfil in retorno:
            perfis.append({
                "id": perfil.id,
                "nome": perfil.nome,
                "ativo": perfil.ativo,
                "acessos": perfil.acessos
            })
        return {"perfis": perfis}
    
    def alterar(self, http_request:HttpRequest):
        data:dict = http_request.data
        if self.perfil_acessos.alterar(data["id_sub"]) is False:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        nome = data.get("nome")
        ativo = data.get("ativo")
        acessos = data.get("acessos")
        if id is None or nome is None or ativo is None or acessos is None:
            return {"msg": "Parâmetros incorretos"}, 415
        perfil_acessos = PerfilAcesso(
            nome=nome,
            id=id,
            ativo=ativo,
            acessos=acessos
        )
        retorno = self.perfil_acessos_controller.alterar(perfil_acessos, data["id_sub"])
        if retorno is not True:
            return {"msg": retorno}, 400
        return {"msg": "Perfil alterado com sucesso"}