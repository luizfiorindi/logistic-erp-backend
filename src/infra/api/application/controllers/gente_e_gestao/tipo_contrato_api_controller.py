from src.domain.auth.auth_controller import AuthController
from src.domain.gente_e_gestao.tipo_contrato.alterar_tipo_contrato import AlterarTipoContrato
from src.domain.gente_e_gestao.tipo_contrato.consultar_tipo_contrato import ConsultarTipoContrato
from src.domain.gente_e_gestao.tipo_contrato.consultar_varios_tipo_contrato import ConsultarVariosTipoContrato
from src.domain.gente_e_gestao.tipo_contrato.excluir_tipo_contrato import ExcluirTipoContrato
from src.domain.gente_e_gestao.tipo_contrato.salvar_tipo_contrato import SalvarTipoContrato
from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato import TipoContrato
from src.infra.api.application.acessos.gente_e_gestao.tipo_contrato_api_acessos import TipoContratoAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class TipoContratoAPIController:
    def __init__(self,
                 auth_controller:AuthController,
                 salvar:SalvarTipoContrato,
                 consultar:ConsultarTipoContrato,
                 alterar:AlterarTipoContrato,
                 excluir:ExcluirTipoContrato,
                 consultar_varios:ConsultarVariosTipoContrato
                ) -> None:
        self.__acessos = TipoContratoAPIAcessos(auth_controller)
        self.__salvar = salvar
        self.__consultar = consultar
        self.__alterar = alterar
        self.__excluir = excluir
        self.__consultar_varios = consultar_varios

    def salvar(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.salvar(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        descricao = data.get("descricao")
        ativo = data.get("ativo")
        if descricao is None or ativo is None:
            return {"msg": "Parâmetros incorretos"}, 415
        tipo_contrato = TipoContrato(-1, descricao, ativo)
        output = self.__salvar.execute(tipo_contrato, id_usuario)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Tipo de contrato salvo com sucesso"}
    
    def consultar(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.consultar(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        _id = data.get("id")
        _descricao = "" if data.get("descricao") is None else data["descricao"]
        if _id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__consultar.execute(_id, _descricao)
        if isinstance(output, str):
            return {"msg": output}, 404
        json = output.toJson()
        return json

    def alterar(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.alterar(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        _id = data.get("id")
        _descricao = data.get("descricao")
        _ativo = data.get("ativo")
        if _id is None or _descricao is None or _ativo is None:
            return {"msg": "Parâmetros incorretos"}, 415
        tipo_contrato = TipoContrato(_id, _descricao, _ativo)
        output = self.__alterar.execute(tipo_contrato, id_usuario)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Tipo de contrato alterado com sucesso"}
    
    def excluir(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.excluir(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        _id = data.get("id")
        if _id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__excluir.execute(_id)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Tipo de contrato excluído com sucesso"}

    def consultar_varios(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.consultar_varios(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        output = self.__consultar_varios.execute()
        if isinstance(output, str):
            return {"msg": output}, 404
        json_list = []
        for tc in output:
            json = tc.toJson()
            json_list.append(json)
        return {"tipo_contrato_list": json_list}