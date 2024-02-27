from src.domain.auth.auth_controller import AuthController
from src.domain.gente_e_gestao.status_colaborador.alterar_status_colaborador import AlterarStatusColaborador
from src.domain.gente_e_gestao.status_colaborador.consultar_status_colaborador import ConsultarStatusColaborador
from src.domain.gente_e_gestao.status_colaborador.consultar_varios_status_colaborador import ConsultarVariosStatusColaborador
from src.domain.gente_e_gestao.status_colaborador.excluir_status_colaborador import ExcluirStatusColaborador
from src.domain.gente_e_gestao.status_colaborador.salvar_status_colaborador import SalvarStatusColaborador
from src.domain.gente_e_gestao.status_colaborador.status_colaborador import StatusColaborador
from src.infra.api.application.acessos.gente_e_gestao.status_colaborador_api_acessos import StatusColaboradorAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class StatusColaboradorAPIController:
    def __init__(self, 
                 auth_controller:AuthController,
                 salvar:SalvarStatusColaborador,
                 consultar:ConsultarStatusColaborador,
                 alterar:AlterarStatusColaborador,
                 excluir:ExcluirStatusColaborador,
                 consultar_varios:ConsultarVariosStatusColaborador
                ) -> None:
        self.__salvar = salvar
        self.__consultar = consultar
        self.__alterar = alterar
        self.__excluir = excluir
        self.__consultar_varios = consultar_varios
        self.__acessos = StatusColaboradorAPIAcessos(auth_controller)

    def salvar(self, http_request:HttpRequest):
        data:dict = http_request.data
        _id_usuario = data["id_sub"]
        acesso = self.__acessos.salvar(_id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        _descricao = data.get("descricao")
        _ativo = data.get("ativo")
        _rsalario = data.get("recebe_salario")
        if _descricao is None or _ativo is None or _rsalario is None:
            return {"msg": "Parâmetros incorretos"}, 415
        status_colaborador = StatusColaborador(-1, _descricao, _ativo, _rsalario)
        output = self.__salvar.execute(status_colaborador, _id_usuario)
        if output is not True:
            return {"msg": output}, 400
        return {"msg": "Status colaborador salvo com sucesso"}

    def consultar(self, http_request:HttpRequest):
        data:dict = http_request.data
        _id_usuario = data["id_sub"]
        acesso = self.__acessos.consultar(_id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        _id = data.get("id")
        _descricao = "" if data.get("descricao") is None else data["descricao"]
        if _id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__consultar.execute(_id, _descricao)
        if isinstance(output, str):
            return {"msg": output}, 404
        json = output.to_json()
        return json
    
    def alterar(self, http_request:HttpRequest):
        data:dict = http_request.data
        _id_usuario = data["id_sub"]
        acesso = self.__acessos.alterar(_id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        _id = data.get("id")
        _descricao = data.get("descricao")
        _ativo = data.get("ativo")
        _rsalario = data.get("recebe_salario")
        if (_id is None or 
            _descricao is None or 
            _ativo is None or 
            _rsalario is None
           ):
            return {"msg": "Parâmetros incorretos"}, 415
        status_colaborador = StatusColaborador(_id, _descricao, _ativo, _rsalario)
        output = self.__alterar.execute(status_colaborador, _id_usuario)
        if output is not True:
            return {"msg": output}, 400
        return {"msg": "Status colaborador alterado com sucesso"}

    def excluir(self, http_request:HttpRequest):
        data:dict = http_request.data
        _id_usuario = data["id_sub"]
        acesso = self.__acessos.excluir(_id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        _id = data.get("id")
        if _id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__excluir.execute(_id)
        if output is not True:
            return {"msg": output}, 400
        return {"msg": "Status colaborador excluído com sucesso"}
    
    def consultar_varios(self, http_request:HttpRequest):
        data:dict = http_request.data
        _id_usuario = data["id_sub"]
        acesso = self.__acessos.consultar_varios(_id_usuario)
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        output = self.__consultar_varios.execute()
        if isinstance(output, str):
            return {"msg": output}, 404
        status_colaborador_list = []
        for stc in output:
            status_colaborador_list.append(stc.to_json())
        return {"status_colaborador_list": status_colaborador_list}