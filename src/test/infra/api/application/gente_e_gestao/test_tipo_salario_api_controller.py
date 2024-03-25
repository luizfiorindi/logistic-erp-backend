from typing import TypedDict

import pytest
import requests # type:ignore

from src.domain.gente_e_gestao.tipo_salario.tipo_salario_repository_database import TipoSalarioRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


Initial = TypedDict("Initial", {
    "auth":dict,
    "auth2":dict,
})

BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"
SALVAR_URL = BASE_URL + "/gente_e_gestao/tipo_salario/salvar"
CONSULTAR_URL = BASE_URL + "/gente_e_gestao/tipo_salario/consultar"
ALTERAR_URL = BASE_URL + "/gente_e_gestao/tipo_salario/alterar"
EXCLUIR_URL = BASE_URL + "/gente_e_gestao/tipo_salario/excluir"
CONSULTAR_VARIOS_URL = BASE_URL + "/gente_e_gestao/tipo_salario/consultar_varios"


@pytest.fixture(scope="module")
def initial():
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

def excluir(desc:str) -> None:
    connection = PyodbcConnection()
    repository = TipoSalarioRepositoryDataBase(connection)
    output = repository.consultar_varios()
    if output is None:
        return
    for ts in output:
        if ts.descricao == desc.upper():
            repository.excluir(ts.id)

class TestSalvar:
    def test_deve_salvar_um_tipo_salario(self, initial:Initial):
        auth = initial["auth"]
        data = {"id": -1, "descricao": "teste", "ativo": True}
        output = requests.post(SALVAR_URL, json=data, headers=auth)
        excluir("teste")
        assert output.status_code == 200

    def test_nao_deve_salvar_um_tipo_salario_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        data = {"id": -1, "ativo": True}
        output = requests.post(SALVAR_URL, json=data, headers=auth)
        assert output.status_code == 415

    def test_nao_deve_salvar_um_tipo_salario_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        data = {"id": -1, "descricao": "teste", "ativo": True}
        output = requests.post(SALVAR_URL, json=data, headers=auth2)
        assert output.status_code == 403
    
    def test_nao_deve_salvar_um_tipo_salario_com_dados_invalidos(self, initial:Initial):
        auth = initial["auth"]
        data = {"id": -1, "descricao": "", "ativo": True}
        output = requests.post(SALVAR_URL, json=data, headers=auth)
        assert output.status_code == 400

class TestConsultar:
    def test_deve_consultar_um_tipo_salario(self, initial:Initial):
        auth = initial["auth"]
        data = {"id": -1, "descricao": "teste", "ativo": True}
        requests.post(SALVAR_URL, json=data, headers=auth)
        output = requests.post(CONSULTAR_URL, json={"id": -1, "descricao": data["descricao"]}, headers=auth)
        json = output.json()
        excluir("teste")
        assert output.status_code == 200
        assert json["descricao"] == "TESTE"
        assert json["ativo"] == True
        assert json["id"] > 0
    
    def test_nao_deve_consultar_um_tipo_salario_com_parametros_incorretos(self, initial:Initial):
         auth = initial["auth"]
         output = requests.post(CONSULTAR_URL, json={}, headers=auth)
         assert output.status_code == 415
    
    def test_nao_deve_consultar_um_tipo_salario_nao_cadastrado(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(CONSULTAR_URL, json={"id": 0}, headers=auth)
        assert output.status_code == 404
    
    def test_nao_deve_consultar_um_tipo_salario_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        output = requests.post(CONSULTAR_URL, json={"id": 0}, headers=auth2)
        assert output.status_code == 403

class TestAlterar:
    def test_deve_alterar_um_tipo_salario(self, initial:Initial):
        auth = initial["auth"]
        data = {"id": -1, "descricao": "teste", "ativo": True}
        requests.post(SALVAR_URL, json=data, headers=auth)
        output = requests.post(CONSULTAR_URL, json={"id": -1, "descricao": data["descricao"]}, headers=auth)
        if output.status_code != 200:
            assert False
        json = output.json()
        data2 = {"id": json["id"], "descricao": json["descricao"], "ativo": False}
        output2 = requests.post(ALTERAR_URL, json=data2, headers=auth)
        excluir("teste")
        assert output2.status_code == 200
    
    def test_nao_deve_alterar_um_tipo_salario_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(ALTERAR_URL, json={}, headers=auth)
        assert output.status_code == 415
    
    def test_nao_deve_alterar_um_tipo_salario_nao_cadastrado(self, initial:Initial):
        auth = initial["auth"]
        data = {"id": -1, "descricao": "teste", "ativo": True}
        output = requests.post(ALTERAR_URL, json=data, headers=auth)
        assert output.status_code == 400
    
    def test_nao_deve_alterar_um_tipo_salario_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        data = {"id": -1, "descricao": "teste", "ativo": True}
        output = requests.post(ALTERAR_URL, json=data, headers=auth2)
        assert output.status_code == 403

class TestExcluir:
    def test_deve_excluir_um_tipo_salario(self, initial:Initial):
        auth = initial["auth"]
        data = {"id": -1, "descricao": "teste", "ativo": True}
        requests.post(SALVAR_URL, json=data, headers=auth)
        output = requests.post(CONSULTAR_URL, json={"id": -1, "descricao": data["descricao"]}, headers=auth)
        if output.status_code != 200:
            assert False
        json = output.json()
        output2 = requests.post(EXCLUIR_URL, json={"id": json["id"]}, headers=auth)
        assert output2.status_code == 200

    def test_nao_deve_excluir_um_tipo_salario_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(EXCLUIR_URL, json={}, headers=auth)
        assert output.status_code == 415

    def test_nao_deve_excluir_um_tipo_salario_nao_cadastrado(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(EXCLUIR_URL, json={"id": -1}, headers=auth)
        assert output.status_code == 400

    def test_nao_deve_excluir_um_tipo_salario_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        output = requests.post(EXCLUIR_URL, json={"id": -1}, headers=auth2)
        assert output.status_code == 403

class TestConsultarVarios:
    def test_deve_consultar_varios_tipo_salario(self, initial:Initial):
        auth = initial["auth"]
        data = {"id": -1, "descricao": "teste", "ativo": True}
        requests.post(SALVAR_URL, json=data, headers=auth)
        requests.post(SALVAR_URL, json=data, headers=auth)
        requests.post(SALVAR_URL, json=data, headers=auth)
        output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth)
        json = output.json()
        excluir("teste")
        assert output.status_code == 200
        assert json.get("tipo_salario_list") is not None
        assert len(json["tipo_salario_list"]) >= 3
    
    def test_nao_deve_consultar_varios_tipo_salario_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth2)
        assert output.status_code == 403

