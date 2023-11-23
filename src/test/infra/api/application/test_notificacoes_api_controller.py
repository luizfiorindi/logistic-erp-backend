import pytest
import requests # type: ignore


BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"
CONSULTAR = BASE_URL + "/notificacoes_usuario/consultar"
CONSULTAR_USUARIO = BASE_URL + "/notificacoes_usuario/consultar_usuario"
ADICIONAR = BASE_URL + "/notificacoes_usuario/adicionar"
REMOVER = BASE_URL + "/notificacoes_usuario/remover"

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
        return [auth, auth2]


def test_deve_executar_o_metodo_consultar_notificacoes_e_retornar_status_200(initial):
    auth = initial[0]
    payload = {"id_usuario": "sistema"}
    output = requests.post(CONSULTAR, json=payload, headers=auth)
    data = output.json()
    notificacoes = data["notificacoes"]
    assert output.status_code == 200
    assert notificacoes
    

def test_deve_executar_o_metodo_consultar_notificacoes_e_retornar_status_403(initial):
    auth2 = initial[1]
    payload = {"id_usuario": "sistema"}
    output = requests.post(CONSULTAR, json=payload, headers=auth2)
    assert output.status_code == 403

def test_deve_executar_o_metodo_consultar_notificacoes_e_retornar_status_415(initial):
    auth = initial[0]
    payload = {"id": "sistema"}
    output = requests.post(CONSULTAR, json=payload, headers=auth)
    assert output.status_code == 415

def test_deve_executar_o_metodo_consultar_notificacoes_usuario_e_retornar_status_200(initial):
    auth = initial[0]
    payload = {"id_usuario": "sistema"}
    output = requests.post(CONSULTAR_USUARIO, json=payload, headers=auth)
    data = output.json()
    notificacoes = data["notificacoes"]
    assert output.status_code == 200
    assert notificacoes

def test_deve_executar_o_metodo_consultar_notificacoes_usuario_e_retornar_status_415(initial):
    auth = initial[0]
    payload = {"id": "sistema"}
    output = requests.post(CONSULTAR_USUARIO, json=payload, headers=auth)
    assert output.status_code == 415

def test_deve_executar_o_metodo_consultar_notificacoes_usuario_e_retornar_status_404(initial):
    auth = initial[0]
    payload = {"id_usuario": "invalido"}
    output = requests.post(CONSULTAR_USUARIO, json=payload, headers=auth)
    assert output.status_code == 404

def test_deve_executar_o_metodo_consultar_notificacoes_usuario_e_retornar_status_403(initial):
    auth2 = initial[1]
    payload = {"id_usuario": "sistema"}
    output = requests.post(CONSULTAR_USUARIO, json=payload, headers=auth2)
    assert output.status_code == 403

def test_deve_executar_o_metodo_adicionar_notificacao_usuario_e_retornar_status_200(initial):
    auth = initial[0]
    payload = {
        "id_usuario": "sistema",
        "id_notificacao": 1
    }
    output = requests.post(ADICIONAR, json=payload, headers=auth)
    assert output.status_code == 200

def test_deve_executar_o_metodo_adicionar_notificacao_usuario_e_retornar_status_415(initial):
    auth = initial[0]
    payload = {"id_usuario": "sistema"}
    output = requests.post(ADICIONAR, json=payload, headers=auth)
    assert output.status_code == 415

def test_deve_executar_o_metodo_adicionar_notificacao_usuario_e_retornar_status_400(initial):
    auth = initial[0]
    payload = {
        "id_usuario": "sistema",
        "id_notificacao": 1
    }
    output = requests.post(ADICIONAR, json=payload, headers=auth)
    assert output.status_code == 400

def test_deve_executar_o_metodo_adicionar_notificacao_usuario_e_retornar_status_403(initial):
    auth2 = initial[1]
    payload = {
        "id_usuario": "sistema",
        "id_notificacao": 1
    }
    output = requests.post(ADICIONAR, json=payload, headers=auth2)
    assert output.status_code == 403

def test_deve_executar_o_metodo_remover_notificacao_usuario_e_retornar_status_200(initial):
    auth = initial[0]
    output = requests.post(CONSULTAR_USUARIO, json={"id_usuario": "sistema"}, headers=auth)
    notificacoes = output.json()
    id_cad_email = 0
    for nt in notificacoes["notificacoes"]:
        if nt["id"] == 1:
            id_cad_email = nt["id_cad_email"]
    payload = {"id_cad_email": id_cad_email}
    output = requests.post(REMOVER, json=payload, headers=auth)
    assert output.status_code == 200

def test_deve_executar_o_metodo_remover_notificacao_usuario_e_retornar_status_415(initial):
    auth = initial[0]
    payload = {}
    output = requests.post(REMOVER, json=payload, headers=auth)
    assert output.status_code == 415

def test_deve_executar_o_metodo_remover_notificacao_usuario_e_retornar_status_403(initial):
    auth2 = initial[1]
    payload = {"id_cad_email": 0}
    output = requests.post(REMOVER, json=payload, headers=auth2)
    assert output.status_code == 403
