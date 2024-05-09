from datetime import datetime
from src.domain.auth.auth_controller import AuthController
from src.domain.financeiro.contas_pagar.alterar_contas_pagar import AlterarContasPagar
from src.domain.financeiro.contas_pagar.alterar_status_contas_pagar import AlterarStatusContasPagar
from src.domain.financeiro.contas_pagar.aprovar_contas_pagar import AprovarContasPagar
from src.domain.financeiro.contas_pagar.baixar_contas_pagar import BaixarContasPagar, Input
from src.domain.financeiro.contas_pagar.cancelar_baixa_contas_pagar import CancelarBaixaContasPagar
from src.domain.financeiro.contas_pagar.consultar_contas_pagar import ConsultarContasPagar
from src.domain.financeiro.contas_pagar.consultar_varios_contas_pagar import ConsultarVariosContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository import FiltrosContasPagar
from src.domain.financeiro.contas_pagar.excluir_contas_pagar import ExcluirContasPagar
from src.domain.financeiro.contas_pagar.lancar_contas_pagar import LancarContasPagar
from src.infra.api.application.acessos.financeiro.contas_pagar_api_acessos import ContasPagarAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class ContasPagarAPIController:
    def __init__(self,
                 auth_controller:AuthController,
                 lancar:LancarContasPagar,
                 consultar_varios:ConsultarVariosContasPagar,
                 alterar:AlterarContasPagar,
                 excluir:ExcluirContasPagar,
                 consultar:ConsultarContasPagar,
                 alterar_status:AlterarStatusContasPagar,
                 aprovar:AprovarContasPagar,
                 baixar:BaixarContasPagar,
                 cancelar_baixa:CancelarBaixaContasPagar
                ) -> None:
        self.__acessos = ContasPagarAPIAcessos(auth_controller)
        self.__lancar = lancar
        self.__consultar_varios = consultar_varios
        self.__alterar = alterar
        self.__excluir = excluir
        self.__consultar = consultar
        self.__alterar_status = alterar_status
        self.__aprovar = aprovar
        self.__baixar = baixar
        self.__cancelar_baixa = cancelar_baixa
    
    def lancar(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.lancar(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        contas_pagar = ContasPagar.fromJson(data)
        if contas_pagar is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__lancar.execute(contas_pagar, id_usuario)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Conta lançada com sucesso"}

    def consultar_varios(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.consultar_varios(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        _centro_custo = -1 if data.get("centro_custo") is None else data["centro_custo"]
        _plano_contas = -1 if data.get("plano_contas") is None else data["plano_contas"]
        _documento = "" if data.get("documento") is None else data["documento"]
        _data_ini_vencimento = data.get("data_ini_vencimento")
        _data_fim_vencimento = data.get("data_fim_vencimento")
        _id_cliente = -1 if data.get("id_cliente") is None else data["id_cliente"]
        _id_colaborador = -1 if data.get("id_colaborador") is None else data["id_colaborador"]
        if _data_ini_vencimento is None or _data_fim_vencimento is None:
            return {"msg": "Parâmetros incorretos"}, 415
        try:
            filtros = FiltrosContasPagar({
                "data_ini_vencimento": datetime.fromisoformat(_data_ini_vencimento),
                "data_fim_vencimento": datetime.fromisoformat(_data_fim_vencimento),
                "centro_custo": _centro_custo,
                "plano_contas": _plano_contas,
                "documento": _documento,
                "id_cliente": _id_cliente,
                "id_colaborador": _id_colaborador,
            })
        except:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__consultar_varios.execute(filtros)
        if isinstance(output, str):
            return {"msg": output}, 404
        json_list = [cp.toJson() for cp in output]
        return {"contas_pagar_list": json_list}

    def alterar(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.alterar(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        contas_pagar = ContasPagar.fromJson(data)
        if contas_pagar is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__alterar.execute(contas_pagar, id_usuario)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Conta alterada com sucesso"}
    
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
        return {"msg": "Conta excluída com sucesso"}

    def consultar(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.consultar(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        _id = data.get("id")
        if _id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__consultar.execute(_id)
        if isinstance(output, str):
            return {"msg": output}, 404
        json = output.toJson()
        return json

    def alterar_status(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.alterar_status(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        _id = data.get("id")
        _id_status = data.get("id_status")
        if _id is None or _id_status is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__alterar_status.execute(_id, _id_status, id_usuario)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Status da conta alterado com sucesso"}

    def aprovar(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.aprovar(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        _id = data.get("id")
        _aprovado = data.get("aprovado")
        if _id is None or _aprovado is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__aprovar.execute(_id, _aprovado, id_usuario)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Aprovação da conta realizada com sucesso"}

    def baixar(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.baixar(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        try:
            input = Input({
                "id": data["id"],
                "id_conta_bancaria": data["id_conta_bancaria"],
                "data_pagamento": datetime.fromisoformat(data["data_pagamento"]),
                "valor_pago": data["valor_pago"],
                "id_usuario": id_usuario
            })
        except:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__baixar.execute(input)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Conta baixada com sucesso"}

    def cancelar_baixa(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.cancelar_baixa(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        _id = data.get("id")
        if _id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__cancelar_baixa.execute(_id, id_usuario)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Baixa da conta cancelada com sucesso"}
