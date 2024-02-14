from typing import TypedDict
import pytest
import requests # type:ignore


Initial = TypedDict("Initial", {
    "auth":dict,
    "auth2":dict,
})

BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"
SALVAR_URL = BASE_URL + "/gente_e_gestao/genero/salvar"
EXCLUIR_URL = BASE_URL + "/gente_e_gestao/genero/excluir"
CONSULTAR_URL = BASE_URL + "/gente_e_gestao/genero/consultar"
CONSULTAR_VARIOS_URL = BASE_URL + "/gente_e_gestao/genero/consultar_varios"
ALTERAR_URL = BASE_URL + "/gente_e_gestao/genero/alterar"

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
    
def test_deve_salvar_e_excluir_um_genero(initial):
    auth = initial["auth"]
    payload1 = {
        "descricao": "teste",
        "ativo": True,
    }
    output = requests.post(SALVAR_URL, json=payload1, headers=auth)
    payload2 = {"id": -1, "descricao": "TESTE"}
    output2 = requests.post(CONSULTAR_URL, json=payload2, headers=auth)
    genero = output2.json()
    payload3 = {"id": genero["id"]}
    output3 = requests.post(EXCLUIR_URL, json=payload3, headers=auth)
    assert output.status_code == 200
    assert output2.status_code == 200
    assert output3.status_code == 200

def test_nao_deve_salvar_um_genero_com_parametros_incorretos(initial):
    auth = initial["auth"]
    payload = {"ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_salvar_um_genero_para_usuario_sem_permissao(initial):
    auth2 = initial["auth2"]
    payload = {
        "descricao": "teste",
        "ativo": True,
    }
    output = requests.post(SALVAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_excluir_um_genero_com_usuario_sem_permissao(initial):
    auth2 = initial["auth2"]
    payload = {"id": -1}
    output = requests.post(EXCLUIR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_excluir_um_genero_com_parametros_incorretos(initial):
    auth = initial["auth"]
    output = requests.post(EXCLUIR_URL, json={}, headers=auth)
    assert output.status_code == 415

def test_nao_deve_excluir_um_genero_nao_cadastrado(initial):
    auth = initial["auth"]
    payload = {"id": -1}
    output = requests.post(EXCLUIR_URL, json=payload, headers=auth)
    assert output.status_code == 400

def test_deve_consultar_um_genero_por_id(initial):
    auth = initial["auth"]
    payload1 = {
        "descricao": "teste",
        "ativo": True,
    }
    requests.post(SALVAR_URL, json=payload1, headers=auth)
    output2 = requests.post(CONSULTAR_URL, json={"id": -1, "descricao":"TESTE"}, headers=auth)
    if output2.status_code != 200:
        assert False
    genero = output2.json()
    payload = {"id": genero["id"]}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    requests.post(EXCLUIR_URL, json={"id": genero["id"]}, headers=auth)
    assert output.status_code == 200

def test_nao_deve_consultar_um_genero_com_usuario_sem_permissao(initial):
    auth2 = initial["auth2"]
    output = requests.post(CONSULTAR_URL, json={"id": -1}, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_consultar_um_genero_com_parametros_incorretos(initial):
    auth = initial["auth"]
    output = requests.post(CONSULTAR_URL, json={}, headers=auth)
    assert output.status_code == 415

def test_nao_deve_consultar_um_genero_nao_cadastrado(initial):
    auth = initial["auth"]
    output = requests.post(CONSULTAR_URL, json={"id": -1}, headers=auth)
    assert output.status_code == 404

def test_deve_consultar_varios_generos(initial):
    auth = initial["auth"]
    payload = {
        "descricao": "teste",
        "ativo": True,
    }
    requests.post(SALVAR_URL, json=payload, headers=auth)
    requests.post(SALVAR_URL, json=payload, headers=auth)
    requests.post(SALVAR_URL, json=payload, headers=auth)
    output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth)
    json = output.json()
    generos = json["generos"]
    for g in generos:
        if g["descricao"] == "TESTE":
            requests.post(EXCLUIR_URL, json={"id": g["id"]}, headers=auth)
    assert output.status_code == 200

def test_nao_deve_consultar_varios_generos_com_usuario_sem_permissao(initial):
    auth2 = initial["auth2"]
    output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth2)
    assert output.status_code == 403

def test_deve_alterar_um_genero(initial):
    auth = initial["auth"]
    payload1 = {   
        "descricao": "teste",
        "ativo": True,
    }
    requests.post(SALVAR_URL, json=payload1, headers=auth)
    output1 = requests.post(CONSULTAR_URL, json={"id": -1, "descricao": "TESTE"}, headers=auth)
    json = output1.json()
    id = json["id"]
    payload2 = {
        "id": id,
        "descricao": "TESTE",
        "ativo": False
    }
    output = requests.post(ALTERAR_URL, json=payload2, headers=auth)
    requests.post(EXCLUIR_URL, json={"id": id}, headers=auth)
    assert output.status_code == 200

def test_nao_deve_alterar_um_genero_com_usuario_sem_permissao(initial):
    auth2 = initial["auth2"]
    payload = {
        "id": -1,
        "descricao": "TESTE",
        "ativo": False
    }
    output = requests.post(ALTERAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_alterar_um_genero_com_parametros_incorretos(initial):
    auth = initial["auth"]
    payload = {"ativo": True}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_alterar_um_genero_nao_cadastrado(initial):
    auth = initial["auth"]
    payload = {"ativo": True, "id": -1, "descricao": "TESTE"}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert output.status_code == 400
