from src.domain.auth.auth_controller import AuthController
from src.domain.gente_e_gestao.tipo_conta.alterar_tipo_conta import AlterarTipoConta
from src.domain.gente_e_gestao.tipo_conta.consultar_tipo_conta import ConsultarTipoConta
from src.domain.gente_e_gestao.tipo_conta.consultar_varios_tipo_conta import ConsultarVariosTipoConta
from src.domain.gente_e_gestao.tipo_conta.excluir_tipo_conta import ExcluirTipoConta
from src.domain.gente_e_gestao.tipo_conta.salvar_tipo_conta import SalvarTipoConta
from src.domain.gente_e_gestao.tipo_conta.tipo_conta import TipoConta
from src.infra.api.application.acessos.gente_e_gestao.tipo_conta_api_acessos import TipoContaAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class TipoContaAPIController:
    def __init__(self,
                 auth_controller:AuthController,
                 salvar:SalvarTipoConta,
                 consultar:ConsultarTipoConta,
                 alterar:AlterarTipoConta,
                 excluir:ExcluirTipoConta,
                 consultar_varios:ConsultarVariosTipoConta
                ) -> None:
        self.__salvar = salvar
        self.__consultar = consultar
        self.__alterar = alterar
        self.__excluir = excluir
        self.__consultar_varios = consultar_varios
        self.__acessos = TipoContaAPIAcessos(auth_controller)

    def salvar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.salvar(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        descricao = data.get("descricao")
        ativo = data.get("ativo")
        if descricao is None or ativo is None:
            return {"msg": "Parâmetros incorretos"}, 415
        tipo_conta = TipoConta(-1, descricao, ativo)
        output = self.__salvar.execute(tipo_conta, data["id_sub"])
        if output is not True:
            return {"msg": output}, 400
        return {"msg": "Tipo de conta salvo com sucesso"}
    
    def consultar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.consultar(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        descricao = "" if data.get("descricao") is None else data["descricao"]
        if id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__consultar.execute(id, descricao)
        if isinstance(output, str):
            return {"msg": output}, 404
        return {
            "id": output.id,
            "descricao": output.descricao,
            "ativo": output.ativo
        }
    
    def alterar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.alterar(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        descricao = data.get("descricao")
        ativo = data.get("ativo")
        if id is None or descricao is None or ativo is None:
            return {"msg": "Parâmetros incorretos"}, 415
        tipo_conta = TipoConta(id, descricao, ativo)
        output = self.__alterar.execute(tipo_conta, data["id_sub"])
        if output is not True:
            return {"msg": output}, 400
        return {"msg": "Tipo de conta alterado com sucesso"}
    
    def excluir(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.excluir(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        if id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__excluir.execute(id)
        if output is not True:
            return {"msg": output}, 400
        return {"msg": "Tipo de conta excluído com sucesso"}
    
    def consultar_varios(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.consultar_varios(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        output = self.__consultar_varios.execute()
        if isinstance(output, str):
            return {"msg": output}, 404
        tipos_conta = []
        for tc in output:
            json = {
                "id": tc.id,
                "descricao": tc.descricao,
                "ativo": tc.ativo
            }
            tipos_conta.append(json)
        return {"tipos_conta": tipos_conta}
