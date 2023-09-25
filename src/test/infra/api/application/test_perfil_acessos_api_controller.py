import requests # type: ignore
import pytest

from src.domain.usuarios.acessos import create_acessos


@pytest.fixture(scope="module")
def inicial():
    BASE_URL = "http://localhost:5000"
    LOGIN_URL = BASE_URL + "/login"
    SALVAR_URL = BASE_URL + "/perfil_acessos/salvar"
    CONSULTAR_URL = BASE_URL + "/perfil_acessos/consultar"
    CONSULTAR_VARIOS_URL = BASE_URL + "/perfil_acessos/consultar_varios"
    ALTERAR_URL = BASE_URL + "/perfil_acessos/alterar"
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
        "SALVAR_URL": SALVAR_URL,
        "CONSULTAR_URL": CONSULTAR_URL,
        "CONSULTAR_VARIOS_URL": CONSULTAR_VARIOS_URL,
        "ALTERAR_URL": ALTERAR_URL,
    }

def test_deve_salvar_um_perfil_acessos(inicial):
    auth = inicial["auth"]
    SALVAR_URL = inicial["SALVAR_URL"]
    acessos = create_acessos()
    payload = {
        "nome": "Perfil teste",
        "acessos": acessos,
        "ativo": True,
        "id_usuario_admin": "SISTEMA", 
    }
    response = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert response.status_code == 200

def test_nao_deve_salvar_um_perfil_acessos_com_parametros_incorretos(inicial):
    auth = inicial["auth"]
    SALVAR_URL = inicial["SALVAR_URL"]
    payload = {
        "nome": "Perfil teste",
        "ativo": True,
    }
    response = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert response.status_code == 415

def test_nao_deve_salvar_um_perfil_acessos_sem_permissao(inicial):
    auth = inicial["auth2"]
    SALVAR_URL = inicial["SALVAR_URL"]
    acessos = create_acessos()
    payload = {
        "nome": "Perfil teste",
        "acessos": acessos,
        "ativo": True,
    }
    response = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert response.status_code == 403

def test_nao_deve_salvar_um_perfil_acessos_com_dados_incorretos(inicial):
    auth = inicial["auth"]
    SALVAR_URL = inicial["SALVAR_URL"]
    acessos = {}
    payload = {
        "nome": "Perfil teste",
        "acessos": acessos,
        "ativo": True,
    }
    response = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert response.status_code == 400

def test_deve_consultar_um_perfil_acessos(inicial):
    auth = inicial["auth"]
    CONSULTAR_URL = inicial["CONSULTAR_URL"]
    payload = {"id": 1}
    response = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert response.status_code == 200

def test_nao_deve_consultar_um_perfil_acessos_com_parametros_incorretos(inicial):
    auth = inicial["auth"]
    CONSULTAR_URL = inicial["CONSULTAR_URL"]
    payload = {}
    response = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert response.status_code == 415

def test_nao_deve_consultar_um_perfil_acessos_sem_permissao(inicial):
    auth = inicial["auth2"]
    CONSULTAR_URL = inicial["CONSULTAR_URL"]
    payload = {"id": 1}
    response = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert response.status_code == 403

def test_nao_deve_consultar_um_perfil_acessos_com_id_invalido(inicial):
    auth = inicial["auth"]
    CONSULTAR_URL = inicial["CONSULTAR_URL"]
    payload = {"id": 0}
    response = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert response.status_code == 404

def test_deve_consultar_varios_perfil_acessos(inicial):
    auth = inicial["auth"]
    CONSULTAR_VARIOS_URL = inicial["CONSULTAR_VARIOS_URL"]
    response = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth)
    assert response.status_code == 200

def test_nao_deve_consultar_varios_perfil_acessos_sem_permissao(inicial):
    auth = inicial["auth2"]
    CONSULTAR_VARIOS_URL = inicial["CONSULTAR_VARIOS_URL"]
    response = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth)
    assert response.status_code == 403

def test_deve_alterar_um_perfil_acessos(inicial):
    auth = inicial["auth"]
    ALTERAR_URL = inicial["ALTERAR_URL"]
    acessos = create_acessos()
    acessos["cTI_PA"] = "1"
    payload = {
        "id": 24,
        "nome": "SUPORTE TERCEIRIZADO",
        "ativo": False,
        "acessos": acessos
    }
    response = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert response.status_code == 200

def test_nao_deve_alterar_um_perfil_acessos_sem_permissao(inicial):
    auth = inicial["auth2"]
    ALTERAR_URL = inicial["ALTERAR_URL"]
    acessos = create_acessos()
    acessos["cTI_PA"] = "1"
    payload = {
        "id": 24,
        "nome": "SUPORTE TERCEIRIZADO",
        "ativo": False,
        "acessos": acessos
    }
    response = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert response.status_code == 403

def test_nao_deve_alterar_um_perfil_acessos_com_parametros_incorretos(inicial):
    auth = inicial["auth"]
    ALTERAR_URL = inicial["ALTERAR_URL"]
    acessos = create_acessos()
    acessos["cTI_PA"] = "1"
    payload = {
        "nome": "SUPORTE TERCEIRIZADO",
        "ativo": False,
        "acessos": acessos
    }
    response = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert response.status_code == 415

def test_nao_deve_alterar_um_perfil_acessos_com_perfil_nao_existente(inicial):
    auth = inicial["auth"]
    ALTERAR_URL = inicial["ALTERAR_URL"]
    acessos = create_acessos()
    acessos["cTI_PA"] = "1"
    payload = {
        "id": 0,
        "nome": "Não Existe",
        "ativo": False,
        "acessos": acessos
    }
    response = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert response.status_code == 400