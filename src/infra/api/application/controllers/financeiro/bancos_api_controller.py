from src.domain.auth.auth_controller import AuthController
from src.domain.financeiro.bancos.alterar_banco import AlterarBanco
from src.domain.financeiro.bancos.banco import Banco
from src.domain.financeiro.bancos.consultar_banco import ConsultarBanco
from src.domain.financeiro.bancos.consultar_varios_banco import ConsultarVariosBanco
from src.domain.financeiro.bancos.salvar_banco import SalvarBanco
from src.infra.api.application.acessos.financeiro.bancos_api_acessos import BancoAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class BancoApiController:
    def __init__(self, 
                 auth_controller: AuthController,
                 salvar_banco: SalvarBanco,
                 alterar_banco: AlterarBanco,
                 consultar_banco: ConsultarBanco,
                 consultar_varios_banco: ConsultarVariosBanco,
                ) -> None:
        self.__acessos = BancoAPIAcessos(auth_controller)
        self.__salvar_banco = salvar_banco
        self.__alterar_banco = alterar_banco
        self.__consultar_banco = consultar_banco
        self.__consultar_varios_banco = consultar_varios_banco

    def salvar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.salvar(data["id_sub"])
        if acesso == False:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        nome = data.get("nome")
        ativo = data.get("ativo")
        if id is None or nome is None or ativo is None:
            return {"msg": "Parâmetros incorretos"}, 415
        banco = Banco(id, nome, ativo)
        output = self.__salvar_banco.execute(banco)
        if output is not True:
            return {"msg": output}, 400
        return {"msg": "Banco salvo com sucesso"}
    
    def alterar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.alterar(data["id_sub"])
        if acesso == False:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        nome = data.get("nome")
        ativo = data.get("ativo")
        if id is None or nome is None or ativo is None:
            return {"msg": "Parâmetros incorretos"}, 415
        banco = Banco(id, nome, ativo)
        output = self.__alterar_banco.execute(banco)
        if output is not True:
            return {"msg": output}, 400
        return {"msg": "Banco alterado com sucesso"}

    def consultar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.consultar(data["id_sub"])
        if acesso == False:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        if id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__consultar_banco.execute(id)
        if isinstance(output, str):
            return {"msg": output}, 404
        return {
            "id": output.id,
            "nome": output.nome,
            "ativo": output.ativo,
        }
        
    def consultar_varios(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.consultar_varios(data["id_sub"])
        if acesso == False:
            return {"msg": "Acesso não autorizado"}, 403
        output = self.__consultar_varios_banco.execute()
        if isinstance(output, str):
            return {"msg": output}, 404
        bancos = []
        for b in output:
            bancos.append({
                "id": b.id,
                "nome": b.nome,
                "ativo": b.ativo,
            })
        return {"bancos": bancos}