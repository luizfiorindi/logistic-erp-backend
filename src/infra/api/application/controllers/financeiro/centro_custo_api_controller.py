from src.domain.auth.auth_controller import AuthController
from src.domain.financeiro.centro_custo.alterar_centro_custo import AlterarCentroCusto
from src.domain.financeiro.centro_custo.centro_custo import CentroCusto
from src.domain.financeiro.centro_custo.consultar_centro_custo import ConsultarCentroCusto
from src.domain.financeiro.centro_custo.consultar_varios_centro_custo import ConsultarVariosCentroCusto
from src.domain.financeiro.centro_custo.salvar_centro_custo import SalvarCentroCusto
from src.infra.api.application.acessos.financeiro.centro_custo_api_acessos import CentroCustoAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class CentroCustoAPIController:
    def __init__(self,
                 auth_controller:AuthController,
                 salvar_cc:SalvarCentroCusto,
                 consultar_varios_cc:ConsultarVariosCentroCusto,
                 alterar_cc: AlterarCentroCusto,
                 consultar_cc: ConsultarCentroCusto,

                ) -> None:
        self.__acessos = CentroCustoAPIAcessos(auth_controller)
        self.__salvar_cc = salvar_cc
        self.__consultar_varios_cc = consultar_varios_cc
        self.__alterar_cc = alterar_cc
        self.__consultar_cc = consultar_cc

    def salvar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.salvar(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        descricao = data.get("descricao")
        ativo = data.get("ativo")
        if descricao is None or ativo is None:
            return {"msg": "Parâmetros incorretos"}, 415
        centro_custo = CentroCusto(-1, descricao, ativo, data["id_sub"])
        output = self.__salvar_cc.execute(centro_custo)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Centro de Custo salvo com sucesso"}
    
    def consultar_varios(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.consultar_varios(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        output = self.__consultar_varios_cc.execute()
        if isinstance(output, str):
            return {"msg": output}, 404
        ccs = []
        for value in output:
            cc = {
                  "id": value.id,
                  "descricao": value.descricao,
                  "ativo": value.ativo
                 }
            ccs.append(cc)
        return {"centros_custo": ccs}
    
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
        cc = CentroCusto(id, descricao, ativo, data["id_sub"])
        output = self.__alterar_cc.execute(cc)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Centro de custo alterado com sucesso"}
    
    def consultar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.consultar(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        if id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__consultar_cc.execute(id)
        if isinstance(output, str):
            return {"msg": output}, 404
        cc = {"id": output.id, 
              "descricao": output.descricao, 
              "ativo": output.ativo
             }
        return cc
