from src.domain.auth.auth_controller import AuthController
from src.domain.usuarios.usuarios import Usuario
from src.domain.usuarios.usuarios_controller import UsuarioController
from src.infra.api.application.acessos.usuarios_api_acessos import UsuarioAPIAcessos


class UsuariosAPIController:
    def __init__(self, usuario_controller: UsuarioController, auth_controller: AuthController) -> None:
        self.usuario_controller = usuario_controller
        self.usuario_acessos = UsuarioAPIAcessos(auth_controller)

    def salvar(self, req: dict, **_):
        if self.usuario_acessos.salvar(req["id_sub"]) == False:
            return {"msg": "Acesso não autorizado"}, 403
        id = req.get("id")
        nome = req.get("nome")
        email = req.get("email")
        senha = str(req.get("senha")) if req.get("senha") else ""
        altera_senha = bool(req.get("altera_senha")) if req.get("altera_senha") is not None else True
        ponto_padrao = req.get("ponto_padrao") 
        ativo = bool(req.get("ativo")) if req.get("ativo") is not None else True
        separador = bool(req.get("separador")) if req.get("separador") else False
        conferente = bool(req.get("conferente")) if req.get("conferente") else False
        if not id or not nome or not email:
            return {"msg": "Parâmetros incorretos"}, 415
        novo_usuario = Usuario(id, nome, email, senha, altera_senha, ponto_padrao, ativo, separador, conferente)
        retorno = self.usuario_controller.salvar(novo_usuario, req["id_sub"])
        if not retorno == True:
            return {"msg": retorno, "status": False}
        return {"msg": "Usuário salvo com sucesso", "status": True}

    def consultar(self, req: dict, **_):
        if self.usuario_acessos.consultar(req["id_sub"]) == False:
            return {"msg": "Acesso não autorizado"}, 403
        id_usuario = req.get("id_usuario")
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

    def excluir(self, req: dict, **_):
        if self.usuario_acessos.excluir(req["id_sub"]) == False:
            return {"msg": "Acesso não autorizado"}, 403
        id_usuario = req.get("id_usuario")
        if not id_usuario:
            return {"msg": "Parâmetros incorretos"}, 415
        retorno = self.usuario_controller.excluir(id_usuario)
        if not retorno == True:
            return {"msg": retorno, "status": False}
        return {"msg": "Usuário excluído com sucesso", "status": True}
    
    def alterar(self, req: dict, **_):
        if self.usuario_acessos.alterar(req["id_sub"]) == False:
            return {"msg": "Acesso não autorizado"}, 403
        id = req.get("id")
        nome = req.get("nome")
        email = req.get("email")
        altera_senha = req.get("altera_senha")
        ponto_padrao = req.get("ponto_padrao")
        ativo = req.get("ativo")
        separador = req.get("separador")
        conferente = req.get("conferente")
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
        retorno = self.usuario_controller.alterar(usuario_alterar, req["id_sub"])
        if not retorno == True:
            return {"msg": retorno, "status": False}
        return {"msg": "Usuário alterado com sucesso", "status": True}

    def altera_senha(self, req: dict, **_):
        if self.usuario_acessos.alterar_senha(req["id_sub"]) == False:
            return {"msg": "Acesso não autorizado"}, 403
        id_usuario = req.get("id_usuario")
        nova_senha = req.get("nova_senha")
        if not id_usuario or not nova_senha:
            return {"msg": "Parâmetros incorretos"}, 415
        retorno = self.usuario_controller.altera_senha(id_usuario, nova_senha)
        if not retorno == True:
            return {"msg": retorno, "status": False}
        return {"msg": "Senha alterada com sucesso", "status": True}
    
    def consultar_usuarios(self, req: dict, **_):
        if self.usuario_acessos.consultar(req["id_sub"]) == False:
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
        