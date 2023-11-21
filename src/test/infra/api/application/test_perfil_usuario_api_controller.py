import requests # type: ignore
import pytest

@pytest.fixture(scope="module")
def inicial():
    BASE_URL = "http://localhost:5000"
    LOGIN_URL = BASE_URL + "/login"
    ADICIONAR_URL = BASE_URL + "/perfil_usuario/adicionar"
    REMOVER_URL = BASE_URL + "/perfil_usuario/remover"
    CONSULTAR_URL = BASE_URL + "/perfil_usuario/consultar"
    try:
        requests.get(BASE_URL)
    except:
        pytest.skip("Precisa de servidor HTTP", allow_module_level=True)
    res = requests.post(LOGIN_URL, json={"id_usuario": "SISTEMA", "senha": "@Autlog124"})
    res2 = requests.post(LOGIN_URL, json={"id_usuario": "SISTEMA2", "senha": "@Autlog122"})
    data = res.json()
    data2 = res2.json()
    access_token = data["access_token"]
    access_token2 = data2["access_token"]
    auth = {"Authorization": f"Bearer {access_token}"}
    auth2 = {"Authorization": f"Bearer {access_token2}"}
    return {
        "auth": auth, 
        "auth2": auth2,
        "ADICIONAR_URL": ADICIONAR_URL,
        "REMOVER_URL": REMOVER_URL,
        "CONSULTAR_URL": CONSULTAR_URL,
    }

def test_deve_adicionar_e_remover_um_perfil(inicial):
    auth = inicial["auth"]
    url_adi = inicial["ADICIONAR_URL"]
    url_rem = inicial["REMOVER_URL"]
    payload = {"id_usuario": "SISTEMA2", "id_perfil": 5}
    res1 = requests.post(url_adi, json=payload, headers=auth)
    res2 = requests.post(url_rem, json=payload, headers=auth)
    assert res1.status_code == 200
    assert res2.status_code == 200

def test_nao_deve_adicionar_um_perfil_com_usuario_sem_permissao(inicial):
    auth = inicial["auth2"]
    url = inicial["ADICIONAR_URL"]
    payload = {"id_usuario": "SISTEMA2", "id_perfil": 5}
    res = requests.post(url, json=payload, headers=auth)
    assert res.status_code == 403

def test_nao_deve_adicionar_um_perfil_com_dados_incorretos(inicial):
    auth = inicial["auth"]
    url = inicial["ADICIONAR_URL"]
    payload = {"id_usuario": "SISTEMA2"}
    res = requests.post(url, json=payload, headers=auth)
    assert res.status_code == 415

def test_nao_deve_adicionar_um_perfil_com_usuario_invalido(inicial):
    auth = inicial["auth"]
    url = inicial["ADICIONAR_URL"]
    payload = {"id_usuario": "invalido", "id_perfil": 5}
    res = requests.post(url, json=payload, headers=auth)
    assert res.status_code == 400

def test_nao_deve_adicionar_um_perfil_com_perfil_invalido(inicial):
    auth = inicial["auth"]
    url = inicial["ADICIONAR_URL"]
    payload = {"id_usuario": "SISTEMA2", "id_perfil": 0}
    res = requests.post(url, json=payload, headers=auth)
    assert res.status_code == 400

def test_nao_deve_remover_um_perfil_com_usuario_sem_permissao(inicial):
    auth = inicial["auth2"]
    url = inicial["REMOVER_URL"]
    payload = {"id_usuario": "SISTEMA2", "id_perfil": 5}
    res = requests.post(url, json=payload, headers=auth)
    assert res.status_code == 403

def test_nao_deve_remover_um_perfil_com_dados_incorretos(inicial):
    auth = inicial["auth"]
    url = inicial["REMOVER_URL"]
    payload = {"id_usuario": "SISTEMA2"}
    res = requests.post(url, json=payload, headers=auth)
    assert res.status_code == 415

def test_nao_deve_remover_um_perfil_com_usuario_invalido(inicial):
    auth = inicial["auth"]
    url = inicial["REMOVER_URL"]
    payload = {"id_usuario": "invalido", "id_perfil": 5}
    res = requests.post(url, json=payload, headers=auth)
    assert res.status_code == 400

def test_nao_deve_remover_um_perfil_com_perfil_invalido(inicial):
    auth = inicial["auth"]
    url = inicial["REMOVER_URL"]
    payload = {"id_usuario": "SISTEMA2", "id_perfil": 0}
    res = requests.post(url, json=payload, headers=auth)
    assert res.status_code == 400

def test_deve_consultar_o_perfil_de_um_usuario(inicial):
    auth = inicial["auth"]
    url_con = inicial["CONSULTAR_URL"]
    url_adi = inicial["ADICIONAR_URL"]
    url_rem = inicial["REMOVER_URL"]
    payload_adi_rem = {"id_usuario": "SISTEMA2", "id_perfil": 5}
    payload_con = {"id_usuario": "SISTEMA2"}
    requests.post(url_adi, json=payload_adi_rem, headers=auth)
    res = requests.post(url_con, json=payload_con, headers=auth)
    requests.post(url_rem, json=payload_adi_rem, headers=auth)
    data = res.json()
    perfis = data["perfis_usuario"]
    perfil_id = 0
    for perfil in perfis:
        if perfil["id"] == 5:
            perfil_id = perfil["id"]
    assert res.status_code == 200
    assert perfil_id == 5

def test_nao_deve_consultar_um_perfil_com_usuario_sem_acesso(inicial):
    auth = inicial["auth2"]
    url = inicial["CONSULTAR_URL"]
    payload = {"id_usuario": "SISTEMA2"}
    res = requests.post(url, json=payload, headers=auth)
    assert res.status_code == 403

def test_nao_deve_consultar_um_perfil_com_parametros_incorretos(inicial):
    auth = inicial["auth"]
    url = inicial["CONSULTAR_URL"]
    payload = {"id": "SISTEMA2"}
    res = requests.post(url, json=payload, headers=auth)
    assert res.status_code == 415

def test_nao_deve_consultar_um_perfil_de_um_usuario_invalido(inicial):
    auth = inicial["auth"]
    url = inicial["CONSULTAR_URL"]
    payload = {"id_usuario": "invalido"}
    res = requests.post(url, json=payload, headers=auth)
    assert res.status_code == 404
