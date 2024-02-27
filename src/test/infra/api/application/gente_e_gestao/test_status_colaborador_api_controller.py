from typing import TypedDict
import pytest
import requests # type:ignore
from src.domain.gente_e_gestao.status_colaborador.status_colaborador_repository_database import StatusColaboradorRepositoryDatabase 
from src.infra.database.pyodbc_connection import PyodbcConnection


Initial = TypedDict("Initial", {
    "auth":dict,
    "auth2":dict,
})

BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"
SALVAR_URL = BASE_URL + "/gente_e_gestao/status_colaborador/salvar"
CONSULTAR_URL = BASE_URL + "/gente_e_gestao/status_colaborador/consultar"
ALTERAR_URL = BASE_URL + "/gente_e_gestao/status_colaborador/alterar"
EXCLUIR_URL = BASE_URL + "/gente_e_gestao/status_colaborador/excluir"
CONSULTAR_VARIOS_URL = BASE_URL + "/gente_e_gestao/status_colaborador/consultar_varios"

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
     repository = StatusColaboradorRepositoryDatabase(connection)
     output = repository.consultar_varios()
     if output is None:
         return
     for stc in output:
         if stc.descricao == desc.upper():
             repository.excluir(stc.id)

class TesteSalvar:
    def test_deve_salvar_um_status_colaborador(self, initial:Initial):
        auth = initial["auth"]
        payload = {"descricao": "teste", "ativo": True, "recebe_salario": True}
        output = requests.post(SALVAR_URL, json=payload, headers=auth)
        excluir("teste")
        assert output.status_code == 200
    
    def test_nao_deve_salvar_um_status_colaborador_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        payload = {"descricao": "teste", "recebe_salario": True}
        output = requests.post(SALVAR_URL, json=payload, headers=auth)
        assert output.status_code == 415

    def test_nao_deve_salvar_um_status_colaborador_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        payload = {"descricao": "teste", "ativo": True, "recebe_salario": True}
        output = requests.post(SALVAR_URL, json=payload, headers=auth2)
        assert output.status_code == 403

    def test_nao_deve_salvar_um_status_colaborador_com_dados_invalidos(self, initial:Initial):
        auth = initial["auth"]
        payload = {"descricao": "", "ativo": True, "recebe_salario": True}
        output = requests.post(SALVAR_URL, json=payload, headers=auth)
        assert output.status_code == 400

class TestConsultar:
    def test_deve_consultar_um_status_colaborador(self, initial:Initial):
        auth = initial["auth"]
        payload = {"descricao": "teste", "ativo": True, "recebe_salario": True}
        requests.post(SALVAR_URL, json=payload, headers=auth)
        payload2 = {"id": -1, "descricao": "TESTE"}
        output = requests.post(CONSULTAR_URL, json=payload2, headers=auth)
        data = output.json()
        excluir("teste")
        assert output.status_code == 200
        assert data["id"] > 0
        assert data["descricao"] == "TESTE"
        assert data["ativo"] is True
        assert data["recebe_salario"] is True

    def test_nao_deve_consultar_um_status_colaborador_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        payload = {"descricao": "TESTE"}
        output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
        assert output.status_code == 415
    
    def test_nao_deve_consultar_um_status_colaborador_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        payload = {"id": -1, "descricao": "TESTE"}
        output = requests.post(CONSULTAR_URL, json=payload, headers=auth2)
        assert output.status_code == 403

    def test_nao_deve_consultar_um_status_colaborador_nao_cadastrado(self, initial:Initial):
        auth = initial["auth"]
        payload = {"id": -1}
        output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
        assert output.status_code == 404

class TestAlterar:
    def test_deve_alterar_um_status_colaborador(self, initial:Initial):
        auth = initial["auth"]
        payload = {"descricao": "teste", "ativo": True, "recebe_salario": True}
        requests.post(SALVAR_URL, json=payload, headers=auth)
        payload2 = {"id": -1, "descricao": "TESTE"}
        output = requests.post(CONSULTAR_URL, json=payload2, headers=auth)
        if output.status_code != 200:
            assert False
        data = output.json()
        payload3 = {
            "id": data["id"], 
            "descricao": data["descricao"], 
            "ativo": False,
            "recebe_salario": False
        }
        output2 = requests.post(ALTERAR_URL, json=payload3, headers=auth)
        output3 = requests.post(CONSULTAR_URL, json={"id": data["id"]}, headers=auth)
        data2 = output3.json()
        excluir("teste")
        assert output2.status_code == 200
        assert output3.status_code == 200
        assert data2["id"] == data["id"]
        assert data2["descricao"] == data["descricao"]
        assert data2["ativo"] is False
        assert data2["recebe_salario"] is False
    
    def test_nao_deve_alterar_um_status_colaborador_com_parametro_incorretos(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(ALTERAR_URL, json={}, headers=auth)
        assert output.status_code == 415

    def test_nao_deve_alterar_um_status_colaborador_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        payload = {
            "id": -1, 
            "descricao": "TESTE",
            "ativo": False,
            "recebe_salario": False
        }
        output = requests.post(ALTERAR_URL, json=payload, headers=auth2)
        assert output.status_code == 403

    def test_nao_deve_alterar_um_status_colaborador_nao_cadastrado(self, initial:Initial):
        auth = initial["auth"]
        payload = {
            "id": -1, 
            "descricao": "TESTE",
            "ativo": False,
            "recebe_salario": False
        }
        output = requests.post(ALTERAR_URL, json=payload, headers=auth)
        assert output.status_code == 400

class TestExcluir:
    def test_deve_excluir_um_status_colaborador(self, initial:Initial):
        auth = initial["auth"]
        payload = {"descricao": "teste", "ativo": True, "recebe_salario": True}
        requests.post(SALVAR_URL, json=payload, headers=auth)
        payload2 = {"id": -1, "descricao": "TESTE"}
        output = requests.post(CONSULTAR_URL, json=payload2, headers=auth)
        if output is None:
            assert False
        data = output.json()
        payload3 = {"id": data["id"]}
        output2 = requests.post(EXCLUIR_URL, json=payload3, headers=auth)
        assert output2.status_code == 200

    def test_nao_deve_excluir_um_status_colaborador_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(EXCLUIR_URL, json={}, headers=auth)
        assert output.status_code == 415

    def test_nao_deve_excluir_um_status_colaborador_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        output = requests.post(EXCLUIR_URL, json={"id": -1}, headers=auth2)
        assert output.status_code == 403

    def test_nao_deve_excluir_um_status_colaborador_nao_cadastrado(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(EXCLUIR_URL, json={"id": -1}, headers=auth)
        assert output.status_code == 400

class TestConsultarVarios:
    def test_deve_consultar_varios_status_colaborador(self, initial:Initial):
        auth = initial["auth"]
        payload = {"descricao": "teste", "ativo": True, "recebe_salario": True}
        requests.post(SALVAR_URL, json=payload, headers=auth)
        requests.post(SALVAR_URL, json=payload, headers=auth)
        requests.post(SALVAR_URL, json=payload, headers=auth)
        output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth)
        data = output.json()
        status_colaborador_list = data["status_colaborador_list"]
        excluir("teste")
        assert output.status_code == 200
        assert isinstance(status_colaborador_list, list)
        assert len(status_colaborador_list) >= 3
        assert status_colaborador_list[0]["id"] > 0
        assert status_colaborador_list[0]["descricao"] is not None
        assert status_colaborador_list[0]["ativo"] is not None
        assert status_colaborador_list[0]["recebe_salario"] is not None

    def test_nao_deve_consultar_varios_status_colaborador_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth2)
        assert output.status_code == 403