from src.domain.auth.auth_controller import AuthController
from src.domain.usuarios.usuarios import Usuario
from src.domain.usuarios.usuarios_controller import UsuarioController
from src.infra.api.application.acessos.usuarios_api_acessos import UsuarioAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class UsuariosAPIController:
    def __init__(self, usuario_controller: UsuarioController, auth_controller: AuthController) -> None:
        self.usuario_controller = usuario_controller
        self.usuario_acessos = UsuarioAPIAcessos(auth_controller)

    def salvar(self, http_request:HttpRequest):
        data:dict = http_request.data
        if self.usuario_acessos.salvar(data["id_sub"]) is False:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        nome = data.get("nome")
        email = data.get("email")
        senha = str(data.get("senha")) if data.get("senha") else ""
        altera_senha = bool(data.get("altera_senha")) if data.get("altera_senha") is not None else True
        ponto_padrao = data.get("ponto_padrao")
        ativo = bool(data.get("ativo")) if data.get("ativo") is not None else True
        separador = bool(data.get("separador")) if data.get("separador") else False
        conferente = bool(data.get("conferente")) if data.get("conferente") else False
        if not id or not nome or not email:
            return {"msg": "Parâmetros incorretos"}, 415
        novo_usuario = Usuario(id, nome, email, senha, altera_senha, ponto_padrao, ativo, separador, conferente)
        retorno = self.usuario_controller.salvar(novo_usuario, data["id_sub"])
        if retorno is not True:
            return {"msg": retorno, "status": False}
        return {"msg": "Usuário salvo com sucesso", "status": True}

    def consultar(self, http_request:HttpRequest):
        data:dict = http_request.data
        if self.usuario_acessos.consultar(data["id_sub"]) is False:
            return {"msg": "Acesso não autorizado"}, 403
        id_usuario = data.get("id_usuario")
        if not id_usuario:
            return {"msg": "Parâmetros incorretos"}, 415
        retorno = self.usuario_controller.consultar(id_usuario)
        if retorno is None:
            return {"msg": "Usuário não encontrado", "usuario": None}, 404
        return {
            "msg": "",
            "usuario": {
                "id": retorno.id,
                "nome": retorno.nome,
                "email": retorno.email,
                "altera_senha": retorno.altera_senha,
                "ativo": retorno.ativo,
                "ponto_padrao": retorno.ponto_padrao,
                "separador": retorno.separador,
                "conferente": retorno.conferente,
                "data_altera_senha": retorno.data_altera_senha,
            }
        }

    def excluir(self, http_request:HttpRequest):
        data:dict = http_request.data
        if self.usuario_acessos.excluir(data["id_sub"]) is False:
            return {"msg": "Acesso não autorizado"}, 403
        id_usuario = data.get("id_usuario")
        if not id_usuario:
            return {"msg": "Parâmetros incorretos"}, 415
        retorno = self.usuario_controller.excluir(id_usuario)
        if retorno is not True:
            return {"msg": retorno, "status": False}
        return {"msg": "Usuário excluído com sucesso", "status": True}
    
    def alterar(self, http_request:HttpRequest):
        data:dict = http_request.data
        if self.usuario_acessos.alterar(data["id_sub"]) is False:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        nome = data.get("nome")
        email = data.get("email")
        altera_senha = data.get("altera_senha")
        ponto_padrao = data.get("ponto_padrao")
        ativo = data.get("ativo")
        separador = data.get("separador")
        conferente = data.get("conferente")
        if (not id
            or not nome
            or not email
            or altera_senha is None
            or ativo is None
            or separador is None
            or conferente is None
            ):
            return {"msg": "Parâmetros incorretos"}, 415
        usuario_alterar = Usuario(id, nome, email, "", altera_senha, ponto_padrao, ativo, separador, conferente)
        retorno = self.usuario_controller.alterar(usuario_alterar, data["id_sub"])
        if retorno is not True:
            return {"msg": retorno, "status": False}
        return {"msg": "Usuário alterado com sucesso", "status": True}

    def altera_senha(self, http_request:HttpRequest):
        data:dict = http_request.data
        if self.usuario_acessos.alterar_senha(data["id_sub"]) is False:
            return {"msg": "Acesso não autorizado"}, 403
        id_usuario = data.get("id_usuario")
        nova_senha = data.get("nova_senha")
        if not id_usuario or not nova_senha:
            return {"msg": "Parâmetros incorretos"}, 415
        retorno = self.usuario_controller.altera_senha(id_usuario, nova_senha)
        if retorno is not True:
            return {"msg": retorno, "status": False}
        return {"msg": "Senha alterada com sucesso", "status": True}

    def consultar_usuarios(self, http_request:HttpRequest):
        data:dict = http_request.data
        if self.usuario_acessos.consultar(data["id_sub"]) is False:
            return {"msg": "Acesso não autorizado"}, 403
        retorno = self.usuario_controller.consultar_usuarios()
        if retorno is None:
            return {"msg": "Usuários não encontrados"}, 404
        usuarios: list[dict] = []
        for us in retorno:
            usuarios.append({
                "id": us.id,
                "nome": us.nome,
                "email": us.email,
                "altera_senha": us.altera_senha,
                "ativo": us.ativo,
                "ponto_padrao": us.ponto_padrao,
                "separador": us.separador,
                "conferente": us.conferente,
                "data_altera_senha": us.data_altera_senha,
            })
        return {
            "usuarios": usuarios
        }
