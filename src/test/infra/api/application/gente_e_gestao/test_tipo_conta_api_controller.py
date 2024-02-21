from tkinter import S
from typing import TypedDict
import pytest
import requests # type:ignore
from src.domain.gente_e_gestao.tipo_conta.tipo_conta_repository_database import TipoContaRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


Initial = TypedDict("Initial", {
    "auth":dict,
    "auth2":dict,
})

BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"
SALVAR_URL = BASE_URL + "/gente_e_gestao/tipo_conta/salvar"
CONSULTAR_URL = BASE_URL + "/gente_e_gestao/tipo_conta/consultar"
ALTERAR_URL = BASE_URL + "/gente_e_gestao/tipo_conta/alterar"
EXCLUIR_URL = BASE_URL + "/gente_e_gestao/tipo_conta/excluir"
CONSULTAR_VARIOS_URL = BASE_URL + "/gente_e_gestao/tipo_conta/consultar_varios"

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
    repository = TipoContaRepositoryDataBase(connection)
    tipos_conta = repository.consultar_varios()
    if tipos_conta is None:
        return
    for tc in tipos_conta:
        if tc.descricao == desc.upper():
            repository.excluir(tc.id)

# SALVAR
def test_deve_salvar_um_tipo_de_conta(initial):
    auth = initial["auth"]
    payload = {"descricao":"teste", "ativo":True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    excluir("teste")
    assert output.status_code == 200

def test_nao_deve_salvar_um_tipo_de_conta_para_usuario_sem_permissao(initial):
    auth = initial["auth2"]
    payload = {"descricao":"teste", "ativo":True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert output.status_code == 403

def test_nao_deve_salvar_um_tipo_de_conta_com_parametros_incorretos(initial):
    auth = initial["auth"]
    output = requests.post(SALVAR_URL, json={}, headers=auth)
    assert output.status_code == 415

def test_nao_deve_salvar_um_tipo_de_conta_com_dados_invalidos(initial):
    auth = initial["auth"]
    payload = {"descricao":"", "ativo":True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert output.status_code == 400

# CONSULTAR
def test_deve_consultar_um_tipo_de_conta(initial):
    auth = initial["auth"]
    payload1 = {"descricao":"teste", "ativo":True}
    requests.post(SALVAR_URL, json=payload1, headers=auth)
    payload2 = {"id": -1, "descricao": "TESTE"}
    output1 = requests.post(CONSULTAR_URL, json=payload2, headers=auth)
    data = output1.json()
    payload3 = {"id": data["id"]}
    output2 = requests.post(CONSULTAR_URL, json=payload3, headers=auth)
    data2 = output2.json()
    excluir("teste")
    assert output1.status_code == 200
    assert output2.status_code == 200
    assert data["descricao"] == "TESTE"
    assert data["ativo"] == True
    assert data2["descricao"] == "TESTE"
    assert data2["ativo"] == True

def test_nao_deve_consultar_um_tipo_de_conta_para_usuario_sem_permissao(initial):
    auth2 = initial["auth2"]
    payload = {"id": -1, "descricao": "TESTE"}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_consultar_um_tipo_de_conta_com_parametros_incorretos(initial):
    auth = initial["auth"]
    payload = {"descricao": "TESTE"}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_consultar_um_tipo_de_conta_nao_cadastrado(initial):
    auth = initial["auth"]
    payload = {"id": -1, "descricao": "TESTE"}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert output.status_code == 404

# ALTERAR
def test_deve_alterar_um_tipo_de_conta(initial):
    auth = initial["auth"]
    payload1 = {"descricao":"teste", "ativo":True}
    requests.post(SALVAR_URL, json=payload1, headers=auth)
    payload2 = {"id": -1, "descricao": "TESTE"}
    output = requests.post(CONSULTAR_URL, json=payload2, headers=auth)
    if output.status_code != 200:
        assert False
    tipo_conta = output.json()
    payload3 = {"id": tipo_conta["id"], "descricao": tipo_conta["descricao"], "ativo": False}
    output2 = requests.post(ALTERAR_URL, json=payload3, headers=auth)
    output3 = requests.post(CONSULTAR_URL, json={"id": tipo_conta["id"]}, headers=auth)
    new_tipo_conta = output3.json()
    excluir("teste")
    assert output2.status_code == 200
    assert new_tipo_conta["id"] == tipo_conta["id"]
    assert new_tipo_conta["descricao"] == tipo_conta["descricao"]
    assert new_tipo_conta["ativo"] is False

def test_nao_deve_alterar_um_tipo_de_conta_para_usuario_sem_permissao(initial):
    auth2 = initial["auth2"]
    payload = {"id": -1, "descricao": "", "ativo": False}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_alterar_um_tipo_de_conta_com_parametros_incorretos(initial):
    auth = initial["auth"]
    payload = {}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_alterar_um_tipo_de_conta_nao_cadastrada(initial):
    auth = initial["auth"]
    payload = {"id": -1, "descricao": "TESTE", "ativo": False}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert output.status_code == 400

# EXCLUIR
def test_deve_excluir_um_tipo_de_conta(initial):
    auth = initial["auth"]
    payload1 = {"descricao": "teste", "ativo": True}
    requests.post(SALVAR_URL, json=payload1, headers=auth)
    output1 = requests.post(CONSULTAR_URL, json={"id": -1, "descricao": "TESTE"}, headers=auth)
    if output1.status_code != 200:
        assert False
    data = output1.json()
    payload2 = {"id": data["id"]}
    output2 = requests.post(EXCLUIR_URL, json=payload2, headers=auth)
    assert output2.status_code == 200

def test_nao_deve_excluir_um_tipo_de_conta_para_usuario_sem_permissao(initial):
    auth2 = initial["auth2"]
    payload = {"id": -1}
    output = requests.post(EXCLUIR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_excluir_um_tipo_de_conta_com_parametros_incorretos(initial):
    auth = initial["auth"]
    payload = {}
    output = requests.post(EXCLUIR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_excluir_um_tipo_de_conta_nao_cadastrado(initial):
    auth = initial["auth"]
    payload = {"id": -1}
    output = requests.post(EXCLUIR_URL, json=payload, headers=auth)
    assert output.status_code == 400

# CONSULTAR_VARIOS
def test_deve_consultar_varios_tipos_de_contas(initial):
    auth = initial["auth"]
    payload1 = {"descricao": "teste", "ativo": True}
    requests.post(SALVAR_URL, json=payload1, headers=auth)
    requests.post(SALVAR_URL, json=payload1, headers=auth)
    requests.post(SALVAR_URL, json=payload1, headers=auth)
    output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth)
    data = output.json()
    tipos_conta = data["tipos_conta"]
    excluir("teste")
    assert output.status_code == 200
    assert isinstance(tipos_conta, list)
    assert len(tipos_conta) >= 3
    assert isinstance(tipos_conta[0]["id"], int)
    assert isinstance(tipos_conta[0]["descricao"], str)
    assert isinstance(tipos_conta[0]["ativo"], bool)

def test_nao_deve_consultar_varios_tipos_de_contas_para_usuario_sem_permissao(initial):
    auth2 = initial["auth2"]
    output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth2)
    assert output.status_code == 403
