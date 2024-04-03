from typing import TypedDict

import pytest
import requests # type:ignore

from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato_repository_database import TipoContratoRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


Initial = TypedDict("Initial", {
    "auth":dict,
    "auth2":dict,
})

BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"
SALVAR_URL = BASE_URL + "/gente_e_gestao/tipo_contrato/salvar"
CONSULTAR_URL = BASE_URL + "/gente_e_gestao/tipo_contrato/consultar"
ALTERAR_URL = BASE_URL + "/gente_e_gestao/tipo_contrato/alterar"
EXCLUIR_URL = BASE_URL + "/gente_e_gestao/tipo_contrato/excluir"
CONSULTAR_VARIOS_URL = BASE_URL + "/gente_e_gestao/tipo_contrato/consultar_varios"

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

def excluir(desc:str) -> None:
    connection = PyodbcConnection()
    repository = TipoContratoRepositoryDataBase(connection)
    tc_list = repository.consultar_varios()
    if tc_list is None:
        return
    for tc in tc_list:
        if tc.descricao == desc.upper():
            repository.excluir(tc.id)

class TestSalvar:
    def test_deve_salvar_um_tipo_de_contrato(self, initial):
        auth = initial["auth"]
        payload = {"descricao": "teste", "ativo": True}
        output = requests.post(SALVAR_URL, json=payload, headers=auth)
        excluir(payload["descricao"])
        assert output.status_code == 200
    
    def test_nao_deve_salvar_um_tipo_de_contrato_com_parametros_incorretos(self, initial):
        auth = initial["auth"]
        payload = {}
        output = requests.post(SALVAR_URL, json=payload, headers=auth)
        assert output.status_code == 415
    
    def test_nao_deve_salvar_um_tipo_de_contrato_com_parametros_invalidos(self, initial):
        auth = initial["auth"]
        payload = {"descricao": "", "ativo": True}
        output = requests.post(SALVAR_URL, json=payload, headers=auth)
        assert output.status_code == 400
    
    def test_nao_deve_salvar_um_tipo_de_contrato_com_usuario_sem_permissao(self, initial):
        auth2 = initial["auth2"]
        payload = {"descricao": "teste", "ativo": True}
        output = requests.post(SALVAR_URL, json=payload, headers=auth2)
        assert output.status_code == 403

class TestConsultar:
    def test_deve_consultar_um_tipo_de_contrato(self, initial):
        auth = initial["auth"]
        payload = {"descricao": "teste", "ativo": True}
        requests.post(SALVAR_URL, json=payload, headers=auth)
        payload2 = {"id": -1, "descricao": payload["descricao"]}
        output = requests.post(CONSULTAR_URL, json=payload2, headers=auth)
        json = output.json()
        excluir(payload["descricao"])
        assert output.status_code == 200
        assert json.get("id") is not None
        assert json.get("descricao") is not None
        assert json.get("ativo") is not None

        
    def test_nao_deve_consultar_um_tipo_de_contrato_nao_cadastrado(self, initial):
        auth = initial["auth"]
        payload = {"id": -1,}
        output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
        assert output.status_code == 404

    def test_nao_deve_consultar_um_tipo_de_contrato_com_parametros_incorretos(self, initial):
        auth = initial["auth"]
        payload = {}
        output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
        assert output.status_code == 415
    
    def test_nao_deve_consultar_um_tipo_de_contrato_com_usuario_sem_permissao(self, initial):
        auth = initial["auth2"]
        payload = {"id": -1,}
        output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
        assert output.status_code == 403

class TestAlterar:
    def test_deve_alterar_um_tipo_de_contrato(self, initial):
        auth = initial["auth"]
        payload = {"descricao": "teste", "ativo": True}
        requests.post(SALVAR_URL, json=payload, headers=auth)
        output = requests.post(CONSULTAR_URL, json={"id": -1, "descricao": payload["descricao"]}, headers=auth)
        if output.status_code != 200:
            assert False
        tc_json = output.json()
        payload2 = {"id": tc_json["id"], "descricao": tc_json["descricao"], "ativo": False}
        output2 = requests.post(ALTERAR_URL, json=payload2, headers=auth)
        output3 = requests.post(CONSULTAR_URL, json={"id": tc_json["id"]}, headers=auth)
        tc_alterado = output3.json()
        excluir(tc_alterado["descricao"])
        assert output2.status_code == 200
        assert output3.status_code == 200
        assert tc_alterado["ativo"] == False
    
    def test_nao_deve_alterar_um_tipo_de_contrato_com_parametros_incorretos(self, initial):
        auth = initial["auth"]
        payload = {"descricao": "teste", "ativo": True}
        output = requests.post(ALTERAR_URL, json=payload, headers=auth)
        assert output.status_code == 415

    def test_nao_deve_alterar_um_tipo_de_contrato_nao_cadastrado(self, initial):
        auth = initial["auth"]
        payload = {"id": -1, "descricao": "teste", "ativo": True}
        output = requests.post(ALTERAR_URL, json=payload, headers=auth)
        assert output.status_code == 400
    
    def test_nao_deve_alterar_um_tipo_de_contrato_com_usuario_sem_permissao(self, initial):
        auth2 = initial["auth2"]
        payload = {"id": -1, "descricao": "teste", "ativo": True}
        output = requests.post(ALTERAR_URL, json=payload, headers=auth2)
        assert output.status_code == 403

class TestExcluir:
    def test_deve_excluir_um_tipo_de_contrato(self, initial):
        auth = initial["auth"]
        payload = {"descricao": "teste", "ativo": True}
        requests.post(SALVAR_URL, json=payload, headers=auth)
        cons_tc = requests.post(CONSULTAR_URL, json={"id": -1, "descricao": payload["descricao"]}, headers=auth)
        if cons_tc is None:
            assert False
        json = cons_tc.json()
        output = requests.post(EXCLUIR_URL, json={"id": json["id"]}, headers=auth)
        assert output.status_code == 200

    def test_nao_deve_excluir_um_tipo_de_contrato_com_parametro_incorretos(self, initial):
        auth = initial["auth"]
        output = requests.post(EXCLUIR_URL, json={}, headers=auth)
        assert output.status_code == 415

    def test_nao_deve_excluir_um_tipo_de_contrato_nao_cadastrado(self, initial):
        auth = initial["auth"]
        output = requests.post(EXCLUIR_URL, json={"id": -1}, headers=auth)
        assert output.status_code == 400
    
    def test_nao_deve_excluir_um_tipo_de_contrato_com_usuario_sem_permissao(self, initial):
        auth2 = initial["auth2"]
        output = requests.post(EXCLUIR_URL, json={"id": -1}, headers=auth2)
        assert output.status_code == 403

class TestConsultarVarios:
    def test_deve_consultar_varios_tipo_de_contrato(self, initial):
        auth = initial["auth"]
        payload = {"descricao": "teste", "ativo": True}
        requests.post(SALVAR_URL, json=payload, headers=auth)
        requests.post(SALVAR_URL, json=payload, headers=auth)
        requests.post(SALVAR_URL, json=payload, headers=auth)
        output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth)
        excluir(payload["descricao"])
        json = output.json()
        tc_list = json["tipo_contrato_list"]
        assert output.status_code == 200
        assert isinstance(tc_list, list)
        assert len(tc_list) >= 3
    
    def test_nao_deve_consultar_varios_tipo_de_contrato_com_usuario_sem_permissao(self, initial):
        auth2 = initial["auth2"]
        output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth2)
        assert output.status_code == 403