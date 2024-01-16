from src.domain.assets.assets import get_data_atual
from src.domain.assets.environ_variables import EnvironVariables
from src.domain.auth.auth_controller import AuthController
from src.domain.financeiro.caixinha.alterar_caixinha import AlterarCaixinha
from src.domain.financeiro.caixinha.caixinha import Caixinha
from src.domain.financeiro.caixinha.consultar_caixinha import ConsultarCaixinha, InputConsultarCaixinha
from src.domain.financeiro.caixinha.excluir_caixinha import ExcluirCaixinha
from src.domain.financeiro.caixinha.exportar_xls_caixinha import ExportarXLSCaixinha, InputXLSCaixinha
from src.domain.financeiro.caixinha.salvar_caixinha import SalvarCaixinha
from src.infra.api.application.acessos.financeiro.caixinha_api_acessos import CaixinhaAPIAcessos
from src.infra.api.http.http_request import HttpRequest
from datetime import datetime


class CaixinhaAPIController:
    def __init__(self,
                 auth_controller:AuthController,
                 salvar_caixinha:SalvarCaixinha,
                 alterar_caixinha:AlterarCaixinha,
                 excluir_caixinha:ExcluirCaixinha,
                 consultar_caixinha:ConsultarCaixinha,
                 exportar_xls:ExportarXLSCaixinha,
                 env_var:EnvironVariables
                ) -> None:
        self.__acessos = CaixinhaAPIAcessos(auth_controller)
        self.__salvar_caixinha = salvar_caixinha
        self.__alterar_caixinha = alterar_caixinha
        self.__excluir_caixinha = excluir_caixinha
        self.__consultar_caixinha = consultar_caixinha
        self.__exportar_xls = exportar_xls
        self.__env_var = env_var

    def salvar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.salvar(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        descricao = data.get("descricao")
        valor = data.get("valor")
        tipo = data.get("tipo")
        data_cx = data.get("data")
        id_categoria = data.get("id_categoria")
        if (descricao is None
            or valor is None 
            or tipo is None
            or data_cx is None
            or id_categoria is None
           ):
            return {"msg": "Parâmetros incorretos"}, 415
        caixinha = Caixinha(-1, descricao, tipo, valor, datetime.fromisoformat(data_cx), id_categoria, data["id_sub"])
        output = self.__salvar_caixinha.execute(caixinha)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Lançamento salvo com sucesso"}

    def alterar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.alterar(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        descricao = data.get("descricao")
        valor = data.get("valor")
        tipo = data.get("tipo")
        data_cx = data.get("data")
        id_categoria = data.get("id_categoria")
        if (id is None
            or descricao is None
            or valor is None
            or tipo is None
            or data_cx is None
            or id_categoria is None
           ):
            return {"msg": "Parâmetros incorretos"}, 415
        caixinha = Caixinha(id, descricao, tipo, valor, datetime.fromisoformat(data_cx), id_categoria, data["id_sub"])
        output = self.__alterar_caixinha.execute(caixinha)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Lançamento alterado com sucesso"}

    def excluir(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.excluir(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        if id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        data_atual = get_data_atual()
        data_ex = datetime(data_atual.year, data_atual.month, data_atual.day, data_atual.hour, data_atual.minute, data_atual.second)
        output = self.__excluir_caixinha.execute(id, data["id_sub"], data_ex)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Lançamento excluído com suecesso"}

    def consultar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.consultar(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        id_categoria = data.get("id_categoria") 
        tipo = data.get("tipo") 
        data_ini = data.get("data_ini") 
        data_fim = data.get("data_fim")
        descricao = data.get("descricao")
        if (id_categoria is None
            or tipo is None
            or data_ini is None
            or data_fim is None
            or descricao is None
           ):
            return {"msg": "Parâmetros incorretos"}, 415
        input_consultar = InputConsultarCaixinha({
            "id_categoria": id_categoria,
            "tipo": tipo,
            "descricao": descricao,
            "data_ini": datetime.fromisoformat(data_ini),
            "data_fim": datetime.fromisoformat(data_fim),
        })
        output = self.__consultar_caixinha.execute(input_consultar)
        if isinstance(output, str):
            return {"msg": output}, 404
        creditos = []
        debitos = []
        saldo = output["saldo"]
        for credito in output["creditos"]:
            json = {
                "id": credito.id,
                "descricao": credito.descricao,
                "tipo": credito.tipo,
                "valor": credito.valor,
                "data": credito.data,
                "id_categoria": credito.id_categoria
            }
            creditos.append(json)
        for debito in output["debitos"]:
            json = {
                "id": debito.id,
                "descricao": debito.descricao,
                "tipo": debito.tipo,
                "valor": debito.valor,
                "data": debito.data,
                "id_categoria": debito.id_categoria
            }
            debitos.append(json)
        return {"saldo": saldo, "creditos": creditos, "debitos": debitos}

    def exportar_xls(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.exportar_xls(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        caixinhas = data.get("caixinhas")
        if caixinhas is None:
            return {"msg": "Parâmetros incorretos"}, 415
        inputs_xls = []
        for caixinha in caixinhas: 
            input_xls = InputXLSCaixinha({
                "categoria": caixinha["categoria"],
                "data": datetime.fromisoformat(caixinha["data"]),
                "descricao": caixinha["descricao"],
                "tipo": caixinha["tipo"],
                "valor": caixinha["valor"]
            })
            inputs_xls.append(input_xls)
        output = self.__exportar_xls.execute(inputs_xls)
        if output["error"] is True:
            return {"msg": output["error_msg"]}, 400
        storage_url = self.__env_var.storage_url
        link = f"{storage_url}/{output['name']}.xlsx"
        return {"link": link}