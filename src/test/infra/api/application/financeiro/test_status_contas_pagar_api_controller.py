from typing import TypedDict

import pytest
import requests # type:ignore

from src.domain.financeiro.status_contas_pagar.status_contas_pagar_repository_database import StatusContasPagarRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection 


Initial = TypedDict("Initial", {
    "auth":dict,
    "auth2":dict,
})

BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"
SALVAR_URL = BASE_URL + "/financeiro/status_contas_pagar/salvar"
CONSULTAR_URL = BASE_URL + "/financeiro/status_contas_pagar/consultar"
ALTERAR_URL = BASE_URL + "/financeiro/status_contas_pagar/alterar"
EXCLUIR_URL = BASE_URL + "/financeiro/status_contas_pagar/excluir"
CONSULTAR_VARIOS_URL = BASE_URL + "/financeiro/status_contas_pagar/consultar_varios"

@pytest.fixture(scope="module")
def initial() -> Initial:
    try:
        requests.get(BASE_URL)
        api_online = True
    except:
        api_online = False
        pytest.skip("Depende de conexão de rede e API", allow_module_level=True)
    auth = {}
    auth2 = {}
    if api_online:
        res = requests.post(LOGIN_URL, json={"id_usuario": "SISTEMA", "senha": "@Autlog124"})
        res2 = requests.post(LOGIN_URL, json={"id_usuario": "SISTEMA2", "senha": "@Autlog122"})
        data = res.json()
        data2 = res2.json()
        access_token = data["access_token"]
        access_token2 = data2["access_token"]
        auth = {"Authorization": f"Bearer {access_token}"}
        auth2 = {"Authorization": f"Bearer {access_token2}"}
        return Initial({
            "auth": auth,
            "auth2": auth2,
        })
    return Initial({
        "auth": {},
        "auth2": {},
    })

def excluir(descricao:str):
    connection = PyodbcConnection()
    repository = StatusContasPagarRepositoryDataBase(connection)
    status_cp_list = repository.consultar_varios()
    if status_cp_list is None:
        return
    for e in status_cp_list:
        if e.descricao == descricao.upper():
            repository.excluir(e.id)

class TestSalvar:
    def test_deve_salvar_um_status_contas_pagar(self, initial:Initial):
        auth = initial["auth"]
        json = {"descricao": "teste", "ativo": True}
        output = requests.post(SALVAR_URL, json=json, headers=auth)
        excluir(str(json["descricao"]))
        assert output.status_code == 200
    
    def test_nao_deve_salvar_um_status_contas_pagar_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        json = {"id": "invalido", "descricao": "teste", "ativo": True}
        output = requests.post(SALVAR_URL, json=json, headers=auth)
        assert output.status_code == 415
    
    def test_nao_deve_salvar_um_status_contas_pagar_com_parametros_invalidos(self, initial:Initial):
        auth = initial["auth"]
        json:dict = {}
        output = requests.post(SALVAR_URL, json=json, headers=auth)
        assert output.status_code == 400

    def test_nao_deve_salvar_um_status_contas_pagar_com_usuarios_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        json = {"descricao": "teste", "ativo": True}
        output = requests.post(SALVAR_URL, json=json, headers=auth2)
        assert output.status_code == 403

class TestConsultar:
    def test_deve_consultar_um_status_contas_pagar(self, initial:Initial):
        auth = initial["auth"]
        json = {"descricao": "teste", "ativo": True}
        requests.post(SALVAR_URL, json=json, headers=auth)
        json_cons = {"id": -1, "descricao": "teste"}
        output = requests.post(CONSULTAR_URL, json=json_cons, headers=auth)
        excluir(str(json["descricao"]))
        json2 = output.json()
        assert output.status_code == 200
        assert json2["id"] > 0
        assert json2["descricao"] == "TESTE"
        assert json2["ativo"] is True

    def test_nao_deve_consultar_um_status_contas_pagar_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        json_cons = {"descricao": "teste"}
        output = requests.post(CONSULTAR_URL, json=json_cons, headers=auth)
        assert output.status_code == 415

    def test_nao_deve_consultar_um_status_contas_pagar_nao_cadastrado(self, initial:Initial):
        auth = initial["auth"]
        json_cons = {"id": -1, "descricao": ""}
        output = requests.post(CONSULTAR_URL, json=json_cons, headers=auth)
        assert output.status_code == 404

    def test_nao_deve_consultar_um_status_contas_pagar_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        json_cons = {"id": -1, "descricao": ""}
        output = requests.post(CONSULTAR_URL, json=json_cons, headers=auth2)
        assert output.status_code == 403

class TestAlterar:
    def test_deve_alterar_um_status_contas_pagar(self, initial:Initial):
        auth = initial["auth"]
        json = {"descricao": "teste", "ativo": True}
        requests.post(SALVAR_URL, json=json, headers=auth)
        json_cons = {"id": -1, "descricao": "teste"}
        output = requests.post(CONSULTAR_URL, json=json_cons, headers=auth)
        if output.status_code != 200:
            assert False
        cons_status_cp = output.json()
        alter_status_cp = {"id": cons_status_cp["id"], "descricao": "teste2", "ativo": False}
        output2 = requests.post(ALTERAR_URL, json=alter_status_cp, headers=auth)
        output3 = requests.post(CONSULTAR_URL, json={"id": alter_status_cp["id"]}, headers=auth)
        new_status = output3.json()
        excluir(alter_status_cp["descricao"])
        assert output2.status_code == 200
        assert new_status["id"] == alter_status_cp["id"]
        assert new_status["descricao"] == str(alter_status_cp["descricao"]).upper()
        assert new_status["ativo"] == alter_status_cp["ativo"]
    
    def test_nao_deve_alterar_um_status_contas_pagar_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        json = {"id": "djdj", "descricao": "", "ativo": True}
        output = requests.post(ALTERAR_URL, json=json, headers=auth)
        assert output.status_code == 415

    def test_nao_deve_alterar_um_status_contas_pagar_nao_cadastrado(self, initial:Initial):
        auth = initial["auth"]
        json = {"id": -1, "descricao": "teste", "ativo": True}
        output = requests.post(ALTERAR_URL, json=json, headers=auth)
        assert output.status_code == 400

    def test_nao_deve_alterar_um_status_contas_pagar_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        json = {"id": -1, "descricao": "teste", "ativo": True}
        output = requests.post(ALTERAR_URL, json=json, headers=auth2)
        assert output.status_code == 403

class TestExluir:
    def test_deve_excluir_um_status_contas_pagar(self, initial:Initial):
        auth = initial["auth"]
        json = {"descricao": "teste", "ativo": True}
        requests.post(SALVAR_URL, json=json, headers=auth)
        json_cons = {"id": -1, "descricao": "teste"}
        output = requests.post(CONSULTAR_URL, json=json_cons, headers=auth)
        if output.status_code != 200:
            assert False
        status_cp = output.json()
        json_excluir = {"id": status_cp["id"]}
        output2 = requests.post(EXCLUIR_URL, json=json_excluir, headers=auth)
        assert output2.status_code == 200

    def test_nao_deve_excluir_um_status_contas_pagar_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(EXCLUIR_URL, json={}, headers=auth)
        assert output.status_code == 415

    def test_nao_deve_excluir_um_status_contas_pagar_nao_cadastrado(self, initial:Initial):
        auth = initial["auth"]
        json = {"id": -1}
        output = requests.post(EXCLUIR_URL, json=json, headers=auth)
        assert output.status_code == 400

    def test_nao_deve_excluir_um_status_contas_pagar_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        json = {"id": -1}
        output = requests.post(EXCLUIR_URL, json=json, headers=auth2)
        assert output.status_code == 403

class TestConsultarVarios:
     def test_deve_consultar_varios_status_contas_pagar(self, initial:Initial):
        auth = initial["auth"]
        json:dict = {"descricao": "teste", "ativo": True}
        requests.post(SALVAR_URL, json=json, headers=auth)
        requests.post(SALVAR_URL, json=json, headers=auth)
        requests.post(SALVAR_URL, json=json, headers=auth)
        output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth)
        excluir(json["descricao"])
        cons_json = output.json()
        status_cp_list = cons_json["status_cp_list"]
        assert output.status_code == 200
        assert len(status_cp_list) >= 3
        assert status_cp_list[0]["id"] > 0
        assert isinstance(status_cp_list[0]["descricao"], str)
        assert isinstance(status_cp_list[0]["ativo"], bool)

     def test_nao_deve_consultar_varios_status_contas_pagar_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth2)
        assert output.status_code == 403
