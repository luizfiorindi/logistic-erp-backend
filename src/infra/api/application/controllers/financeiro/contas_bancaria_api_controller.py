from src.domain.auth.auth_controller import AuthController
from src.domain.financeiro.contas_bancaria.alterar_conta_bancaria import AlterarContaBancaria
from src.domain.financeiro.contas_bancaria.consultar_conta_bancaria import ConsultarContaBancaria
from src.domain.financeiro.contas_bancaria.consultar_varios_conta_bancaria import ConsultarVariosContaBancaria
from src.domain.financeiro.contas_bancaria.conta_bancaria import ContaBancaria
from src.domain.financeiro.contas_bancaria.salvar_conta_bancaria import SalvarContaBancaria
from src.infra.api.application.acessos.financeiro.conta_bancaria_api_acessos import ContaBancariaAPIAcessos
from src.infra.api.http.http_request import HttpRequest


class ContaBancariaAPIController:
    def __init__(self,
                 auth_controller: AuthController,
                 salvar_conta_bancaria: SalvarContaBancaria,
                 alterar_conta_bancaria: AlterarContaBancaria,
                 consultar_conta_bancaria: ConsultarContaBancaria,
                 consultar_varios_conta_bancaria: ConsultarVariosContaBancaria
                ) -> None:
        self.__acessos = ContaBancariaAPIAcessos(auth_controller)
        self.__salvar_conta_bancaria = salvar_conta_bancaria
        self.__alterar_conta_bancaria = alterar_conta_bancaria
        self.__consultar_conta_bancaria = consultar_conta_bancaria
        self.__consultar_varios_conta_bancaria = consultar_varios_conta_bancaria

    def salvar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.salvar(data["id_sub"])
        if acesso == False:
            return {"msg": "Acesso não autorizado"}, 403
        id_banco = data.get("id_banco")
        descricao = data.get("descricao")
        conta = data.get("conta")
        ativo = data.get("ativo")
        if id_banco is None or descricao is None or conta is None or ativo is None:
            return {"msg": "Parâmetros incorretos"}, 415
        conta_bancaria = ContaBancaria(None, id_banco, descricao, conta, ativo)
        output = self.__salvar_conta_bancaria.execute(conta_bancaria)
        if output is not True:
            return {"msg": output}, 400
        return {"msg": "Conta bancária cadastrada com sucesso"}
    
    def consultar_varios(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.consultar_varios(data["id_sub"])
        if acesso == False:
            return {"msg": "Acesso não autorizado"}, 403
        output = self.__consultar_varios_conta_bancaria.execute()
        if isinstance(output, str):
            return {"msg": output}, 404
        contas_bancaria = []
        for value in output:
            conta = {
                "id": value.id,
                "id_banco": value.id_banco,
                "descricao": value.descricao,
                "conta": value.conta,
                "ativo": value.ativo,
            }
            contas_bancaria.append(conta)
        return {"contas_bancaria": contas_bancaria}

    def alterar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.alterar(data["id_sub"])
        if acesso == False:
           return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        id_banco = data.get("id_banco")
        descricao = data.get("descricao")
        conta = data.get("conta")
        ativo = data.get("ativo")
        if id is None or id_banco is None or descricao is None or conta is None or ativo is None:
            return {"msg": "Parâmetros incorretos"}, 415
        conta_bancaria = ContaBancaria(id, id_banco, descricao, conta, ativo)
        output = self.__alterar_conta_bancaria.execute(conta_bancaria)
        if output is not True:
            return {"msg": output}, 400
        return {"msg": "Conta bancária alterada com sucesso"}
    
    def consultar(self, http_request:HttpRequest):
        data:dict = http_request.data
        acesso = self.__acessos.consultar(data["id_sub"])
        if acesso == False:
           return {"msg": "Acesso não autorizado"}, 403
        id = data.get("id")
        if id is None:
            return {"msg": "Parâmetros incorretos"}, 415
        output = self.__consultar_conta_bancaria.execute(id)
        if isinstance(output, str):
            return {"msg": output}, 404
        conta_bancaria = {
            "id": output.id,
            "id_banco": output.id_banco,
            "descricao": output.descricao,
            "conta": output.conta,
            "ativo": output.ativo,
        }
        return {"conta_bancaria": conta_bancaria}