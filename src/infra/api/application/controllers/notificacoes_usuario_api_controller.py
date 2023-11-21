from src.domain.auth.auth_controller import AuthController
from src.domain.usuarios.notificacao_usuario import NotificacaoUsuario
from src.domain.usuarios.notificacoes_usuario_controller import NotificacoesUsuarioController
from src.infra.api.application.acessos.notificacoes_usuario_api_acessos import NotificacoesUsuarioAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class NotificacoesUsuarioAPIController:
    def __init__(self, 
                 nu_controller: NotificacoesUsuarioController, 
                 auth_controller: AuthController
                 ) -> None:
        self.__nu_controller = nu_controller
        self.__acessos = NotificacoesUsuarioAPIAcessos(auth_controller)

    def consultar_notificacoes(self, http_request:HttpRequest):
        data:dict = http_request.data
        if self.__acessos.consultar(data["id_sub"]) == False:
            return {"msg": "Acesso não autorizado"}, 403
        id_usuario = data.get("id_usuario")
        if id_usuario is None:
            return {"msg": "Parâmetros incorretos"}, 415
        retorno = self.__nu_controller.consultar_notificacoes(id_usuario)
        if isinstance(retorno, str):
            return {"msg": retorno}, 404
        notificacoes = []
        for nt in retorno:
            notificacoes.append({
                "id": nt.id,
                "nome": nt.nome,
                "descricao": nt.descricao,
            })
        return {"notificacoes": notificacoes}
    
    def consultar_notificacoes_usuario(self, http_request:HttpRequest):
        data:dict = http_request.data
        if self.__acessos.consultar_usuario(data["id_sub"]) == False:
            return {"msg": "Acesso não autorizado"}, 403
        id_usuario = data.get("id_usuario")
        if id_usuario is None:
            return {"msg": "Parâmetros incorretos"}, 415
        retorno = self.__nu_controller.consultar_notificacoes_usuario(id_usuario)
        if isinstance(retorno, str):
            return {"msg": retorno}, 404
        notificacoes = []
        for nt in retorno:
            notificacoes.append({
                "id": nt.id,
                "nome": nt.nome,
                "descricao": nt.descricao,
                "id_cad_email": nt.id_cad_email
            })
        return {"notificacoes": notificacoes}
    
    def adicionar_notificacao(self, http_request:HttpRequest):
        data:dict = http_request.data
        if self.__acessos.adicionar(data["id_sub"]) == False:
            return {"msg": "Acesso não autorizado"}, 403
        id_usuario = data.get("id_usuario")
        id_notificacao = data.get("id_notificacao")
        if id_usuario is None or id_notificacao is None:
            return {"msg": "Parâmetros incorretos"}, 415
        notificacao = NotificacaoUsuario(id=id_notificacao, nome="", descricao="")
        retorno = self.__nu_controller.adicionar_notificacao(notificacao, id_usuario, data["id_sub"])
        if isinstance(retorno, str):
            return {"msg": retorno}, 400
        return {"msg": "Notificação adicionada com sucesso"}
    
    def remover_notificacao(self, http_request:HttpRequest):
        data:dict = http_request.data
        if self.__acessos.remover(data["id_sub"]) == False:
            return {"msg": "Acesso não autorizado"}, 403
        id_cad_email = data.get("id_cad_email")
        if id_cad_email is None:
            return {"msg": "Parâmetros incorretos"}, 415
        notificacao = NotificacaoUsuario(id=0, nome="", descricao="", id_cad_email=id_cad_email)
        retorno = self.__nu_controller.remover_notificacao(notificacao)
        if isinstance(retorno, str):
            return {"msg": retorno}, 400
        return {"msg": "Notificação removida com sucesso"}