from src.domain.auth.auth_controller import AuthController
from src.domain.gente_e_gestao.tipo_salario.alterar_tipo_salario import AlterarTipoSalario
from src.domain.gente_e_gestao.tipo_salario.consultar_tipo_salario import ConsultarTipoSalario
from src.domain.gente_e_gestao.tipo_salario.consultar_varios_tipo_salario import ConsultarVariosTipoSalario
from src.domain.gente_e_gestao.tipo_salario.excluir_tipo_salario import ExcluirTipoSalario
from src.domain.gente_e_gestao.tipo_salario.salvar_tipo_salario import SalvarTipoSalario
from src.domain.gente_e_gestao.tipo_salario.tipo_salario import TipoSalario
from src.infra.api.application.acessos.gente_e_gestao.tipo_salario_api_acessos import TipoSalarioAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class TipoSalarioAPIController:
    def __init__(self,
                 auth_controller:AuthController,
                 salvar:SalvarTipoSalario,
                 consultar:ConsultarTipoSalario,
                 alterar:AlterarTipoSalario,
                 excluir:ExcluirTipoSalario,
                 consultar_varios:ConsultarVariosTipoSalario
                ) -> None:
        self.__acessos = TipoSalarioAPIAcessos(auth_controller)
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
        id = data.get("id")
        desc = data.get("descricao")
        ativo = data.get("ativo")
        if id is None or desc is None or ativo is None:
            return {"msg": "Parâmetros incorretos"}, 415
        tipo_salario = TipoSalario(id, desc, ativo)
        output = self.__salvar.execute(tipo_salario, id_usuario)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Tipo salário salvo com sucesso"}

    def consultar(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.consultar(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        desc = "" if data.get("descricao") is None else data["descricao"]
        if id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__consultar.execute(id, desc.upper())
        if isinstance(output, str):
            return {"msg": output}, 404
        json = output.to_json()
        return json
    
    def alterar(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.alterar(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        descricao = data.get("descricao")
        ativo = data.get("ativo")
        if id is None or descricao is None or ativo is None:
            return {"msg": "Parâmetros incorretos"}, 415
        tipo_salario = TipoSalario(id, descricao, ativo)
        output = self.__alterar.execute(tipo_salario, id_usuario)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Tipo salário alterado com sucesso"}

    def excluir(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.excluir(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        if id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__excluir.execute(id)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Tipo de salário excluído com sucesso"}
    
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
        for ts in output:
            json = ts.to_json()
            json_list.append(json)
        return {"tipo_salario_list": json_list}