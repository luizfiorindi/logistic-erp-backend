from src.domain.auth.auth_controller import AuthController
from src.domain.gente_e_gestao.colaborador.alterar_colaborador import AlterarColaborador
from src.domain.gente_e_gestao.colaborador.colaborador import Colaborador
from src.domain.gente_e_gestao.colaborador.consultar_colaborador import ConsultarColaborador
from src.domain.gente_e_gestao.colaborador.consultar_varios_colaborador import ConsultarColaboradorFiltros, ConsultarVariosColaborador
from src.domain.gente_e_gestao.colaborador.salvar_colaborador import SalvarColaborador
from src.infra.api.application.acessos.gente_e_gestao.colaborador_api_acessos import ColaboradorAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class ColaboradorAPIController:
    def __init__(self,
                 auth_controller:AuthController,
                 salvar:SalvarColaborador,
                 alterar:AlterarColaborador,
                 consultar:ConsultarColaborador,
                 consultar_varios:ConsultarVariosColaborador
                ) -> None:
        self.__salvar = salvar
        self.__alterar = alterar
        self.__consultar = consultar
        self.__consultar_varios = consultar_varios
        self.__acessos = ColaboradorAPIAcessos(auth_controller)

    def salvar(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.salvar(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        colaborador = Colaborador.fromJson(data)
        if colaborador is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__salvar.execute(colaborador, id_usuario)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Colaborador salvo com sucesso"}

    def consultar_varios(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.consultar_varios(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        _cpf = data.get("cpf")
        _nome = data.get("nome")
        _id_status = data.get("id_status")
        filtros = ConsultarColaboradorFiltros({
            "cpf": _cpf,
            "nome": _nome,
            "id_status": _id_status,
        })
        output = self.__consultar_varios.execute(filtros)
        if isinstance(output, str):
            return {"msg": output}, 404
        json_list = []
        for col in output:
            json = col.toJson()
            json_list.append(json)
        return {"colaboradores": json_list}

    def alterar(self, http_request:HttpRequest):
        data:dict = http_request.data
        id_usuario = data["id_sub"]
        acesso = self.__acessos.alterar(id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        colaborador = Colaborador.fromJson(data)
        if colaborador is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__alterar.execute(colaborador, id_usuario)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Colaborador alterado com sucesso"}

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
