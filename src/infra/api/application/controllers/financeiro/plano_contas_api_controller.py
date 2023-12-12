from src.domain.auth.auth_controller import AuthController
from src.domain.financeiro.plano_contas.alterar_plano_contas import ALterarPlanoContas
from src.domain.financeiro.plano_contas.consultar_plano_contas import ConsultarPlanoContas
from src.domain.financeiro.plano_contas.consultar_varios_plano_contas import ConsultarVariosPlanoContas
from src.domain.financeiro.plano_contas.salvar_plano_contas import SalvarPlanoContas
from src.domain.financeiro.plano_contas.plano_contas import PlanoContas
from src.infra.api.application.acessos.financeiro.plano_contas_api_acessos import PlanoContasAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class PlanoContasAPIController:
    def __init__(self, 
                 auth_controller:AuthController,
                 salvar_plano_contas:SalvarPlanoContas,
                 consultar_varios_plano_contas:ConsultarVariosPlanoContas,
                 consultar_plano_contas:ConsultarPlanoContas,
                 alterar_plano_contas:ALterarPlanoContas,
                ) -> None:
        self.__acessos = PlanoContasAPIAcessos(auth_controller)
        self.__salvar_plano_contas = salvar_plano_contas
        self.__consultar_varios_plano_contas = consultar_varios_plano_contas
        self.__consultar_plano_contas = consultar_plano_contas
        self.__alterar_plano_contas = alterar_plano_contas
       
    def salvar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.salvar(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        id_centro_custo = data.get("id_centro_custo")
        descricao = data.get("descricao")
        ativo = data.get("ativo")
        if id_centro_custo is None or descricao is None or ativo is None:
            return {"msg": "Parâmetros incorretos"}, 415
        plano_contas = PlanoContas(-1, id_centro_custo, descricao, ativo, data["id_sub"])
        output = self.__salvar_plano_contas.execute(plano_contas)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Plano de contas salvo com sucesso"}
    
    def consultar_varios(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.consultar_varios(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        output = self.__consultar_varios_plano_contas.execute()
        if isinstance(output, str):
            return {"msg": output}, 404
        planos_contas = []
        for pl in output:
            json = {
                    "id": pl.id,
                    "id_centro_custo": pl.id_centro_custo,
                    "descricao": pl.descricao,
                    "ativo": pl.ativo
                   }
            planos_contas.append(json)
        return {"planos_contas": planos_contas}

    def consultar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.consultar(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        if id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__consultar_plano_contas.execute(id)
        if isinstance(output, str):
            return {"msg": output}, 404
        json = {
                "id": output.id,
                "id_centro_custo": output.id_centro_custo,
                "descricao": output.descricao,
                "ativo": output.ativo
               }
        return json
    
    def alterar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.alterar(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        id_centro_custo = data.get("id_centro_custo")
        descricao = data.get("descricao")
        ativo = data.get("ativo")
        if id is None or id_centro_custo is None or descricao is None or ativo is None:
            return {"msg": "Parâmetros incorretos"}, 415
        plano_contas = PlanoContas(id, id_centro_custo, descricao, ativo, data["id_sub"])
        output = self.__alterar_plano_contas.execute(plano_contas)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Plano de contas alterado com sucesso"}

        