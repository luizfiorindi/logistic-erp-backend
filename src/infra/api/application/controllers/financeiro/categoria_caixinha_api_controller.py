from src.domain.auth.auth_controller import AuthController
from src.domain.financeiro.caixinha.categoria_caixinha.alterar_categoria_caixinha import AlterarCategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha import CategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.consultar_categoria_caixinha import ConsultarCategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.consultar_varios_categoria_caixinha import ConsultarVariosCategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.salvar_categoria_caixinha import SalvarCategoriaCaixinha
from src.infra.api.application.acessos.financeiro.categoria_caixinha_api_acessos import CategoriaCaixinhaAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class CategoriaCaixinhaAPIController:
    def __init__(self, 
                 auth_controller:AuthController,
                 salvar_categoria:SalvarCategoriaCaixinha,
                 alterar_categoria:AlterarCategoriaCaixinha,
                 consultar_categoria:ConsultarCategoriaCaixinha,
                 consultar_varios_categoria:ConsultarVariosCategoriaCaixinha
                ) -> None:
        self.__acessos = CategoriaCaixinhaAPIAcessos(auth_controller)
        self.__salvar_categoria = salvar_categoria
        self.__alterar_categoria = alterar_categoria
        self.__consultar_categoria = consultar_categoria
        self.__consultar_varios_categoria = consultar_varios_categoria
    
    def salvar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.salvar(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        descricao = data.get("descricao")
        ativo = data.get("ativo")
        if descricao is None or ativo is None:
            return {"msg": "Parâmetros incorretos"}, 415
        categoria = CategoriaCaixinha(-1, descricao, ativo, data["id_sub"])
        output = self.__salvar_categoria.execute(categoria)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Categoria salva com sucesso"}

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
        categoria = CategoriaCaixinha(id, descricao, ativo, data["id_sub"])
        output = self.__alterar_categoria.execute(categoria)
        if isinstance(output, str):
            return {"msg": output}, 400
        return {"msg": "Categoria alterada com sucesso"}
    
    def consultar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.consultar(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        if id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__consultar_categoria.execute(id)
        if isinstance(output, str):
            return {"msg": output}, 404
        return {
            "id": output.id,
            "descricao": output.descricao,
            "ativo": output.ativo
        }
    
    def consultar_varios(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.consultar_varios(data["id_sub"])
        if not acesso:
            return {"msg": "Acesso não autorizado"}, 403
        output = self.__consultar_varios_categoria.execute()
        if isinstance(output, str):
            return {"msg": output}, 404
        categorias = []
        for cat in output:
            data = {
                "id": cat.id,
                "descricao": cat.descricao,
                "ativo": cat.ativo
            }
            categorias.append(data)
        return {"categorias": categorias}