from src.domain.auth.auth_controller import AuthController
from src.domain.financeiro.status_contas_pagar.alterar_status_contas_pagar import AlterarStatusContasPagar
from src.domain.financeiro.status_contas_pagar.consultar_status_contas_pagar import ConsultarStatusContasPagar
from src.domain.financeiro.status_contas_pagar.consultar_varios_status_contas_pagar import ConsultarVariosStatusContasPagar
from src.domain.financeiro.status_contas_pagar.excluir_status_contas_pagar import ExcluirStatusContasPagar
from src.domain.financeiro.status_contas_pagar.salvar_status_contas_pagar import SalvarStatusContasPagar
from src.domain.financeiro.status_contas_pagar.status_contas_pagar import StatusContasPagar
from src.infra.api.application.acessos.financeiro.status_contas_pagar_api_acessos import StatusContasPagarAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class StatusContasPagarAPIController:
    def __init__(self,
                 auth_controller:AuthController,
                 salvar:SalvarStatusContasPagar,
                 alterar:AlterarStatusContasPagar,
                 excluir:ExcluirStatusContasPagar,
                 consultar:ConsultarStatusContasPagar,
                 consultar_varios:ConsultarVariosStatusContasPagar
                ) -> None:
        self.__salvar = salvar
        self.__alterar = alterar
        self.__excluir = excluir
        self.__consultar = consultar
        self.__consultar_varios = consultar_varios
        self.__acessos = StatusContasPagarAPIAcessos(auth_controller)

    def salvar(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.salvar(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        status_cp = StatusContasPagar.fromJson(data)
        if status_cp is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__salvar.execute(status_cp, id_usuario)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Status contas a pagar salvo com sucesso"}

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
        status_cp = StatusContasPagar.fromJson(data)
        if status_cp is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__alterar.execute(status_cp, id_usuario)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Status contas a pagar alterado com sucesso"}
    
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
        return {"msg": "Status contas a pagar excluído com sucesso"}

    def consultar_varios(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.consultar_varios(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        output = self.__consultar_varios.execute()
        if isinstance(output, str):
            return {"msg": output}, 404
        status_cp_list = [status_cp.toJson() for status_cp in output]
        return {"status_cp_list": status_cp_list}
    