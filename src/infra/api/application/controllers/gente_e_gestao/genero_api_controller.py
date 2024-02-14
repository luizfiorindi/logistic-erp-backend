from src.domain.auth.auth_controller import AuthController
from src.domain.gente_e_gestao.genero.alterar_genero import AlterarGenero
from src.domain.gente_e_gestao.genero.consultar_genero import ConsultarGenero
from src.domain.gente_e_gestao.genero.consultar_varios_genero import ConsultarVariosGenero
from src.domain.gente_e_gestao.genero.excluir_genero import ExcluirGenero
from src.domain.gente_e_gestao.genero.genero import Genero
from src.domain.gente_e_gestao.genero.salvar_genero import SalvarGenero
from src.infra.api.application.acessos.gente_e_gestao.genero_api_acessos import GeneroAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class GeneroAPIController:
    def __init__(self,
                 auth_controller:AuthController,
                 salvar:SalvarGenero,
                 excluir:ExcluirGenero,
                 consultar:ConsultarGenero,
                 consultar_varios:ConsultarVariosGenero,
                 alterar:AlterarGenero
                ) -> None:
        self.__salvar = salvar
        self.__exluir = excluir
        self.__consultar = consultar
        self.__consultar_varios = consultar_varios
        self.__alterar = alterar
        self.__acessos = GeneroAPIAcessos(auth_controller)
    
    def salvar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.salvar(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        descricao = data.get("descricao")
        ativo = data.get("ativo")
        if descricao is None or ativo is None:
            return {"msg": "Parâmetros incorretos"}, 415
        genero = Genero(-1, descricao, ativo)
        output = self.__salvar.execute(genero, data["id_sub"])
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Gênero salvo com sucesso"}

    def excluir(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.excluir(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        _id = data.get("id")
        if _id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__exluir.execute(_id)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Gênero excluído com sucesso"}

    def consultar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.consultar(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        _id = data.get("id")
        desc = "" if data.get("descricao") is None else data["descricao"]
        if _id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__consultar.execute(_id, desc)
        if isinstance(output, str):
            return {"msg": output}, 404
        payload = {
            "id": output.id,
            "descricao": output.descricao,
            "ativo": True if output.ativo == "1" else False,
        }
        return payload

    def consultar_varios(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.consultar_varios(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        output = self.__consultar_varios.execute()
        if isinstance(output, str):
            return {"msg": output}, 404
        generos = []
        for genero in output:
            json = {
                "id": genero.id,
                "descricao": genero.descricao,
                "ativo": genero.ativo
            }
            generos.append(json)
        return {"generos": generos}
    
    def alterar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.alterar(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        _id = data.get("id")
        ativo = data.get("ativo")
        descricao = data.get("descricao")
        if _id is None or ativo is None or descricao is None:
            return {"msg": "Parâmetros incorretos"}, 415
        genero = Genero(_id, descricao, ativo)
        output = self.__alterar.execute(genero, data["id_sub"])
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Gênero alterado com sucesso"}
