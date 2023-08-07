import requests # type: ignore
import pytest


@pytest.fixture(scope="module")
def inicial():
    BASE_URL = "http://localhost:5000"
    LOGIN_URL = BASE_URL + "/login"
    SALVAR_URL = BASE_URL + "/usuarios/salvar"
    EXCLUIR_URL = BASE_URL + "/usuarios/excluir"
    CONSULTAR_URL = BASE_URL + "/usuarios/consultar"
    ALTERAR_URL = BASE_URL + "/usuarios/alterar"
    ALTERA_SENHA_URL = BASE_URL + "/usuarios/alterar_senha"
    CONSULTAR_USUARIOS_URL = BASE_URL + "/usuarios/consultar_varios"
    try:
        requests.get(BASE_URL)
    except:
        pytest.skip("Precisa de servidor HTTP", allow_module_level=True)

    res = requests.post(LOGIN_URL, json={"id_usuario": "USUARIO.TESTE", "senha": "@Autlog124"})
    res2 = requests.post(LOGIN_URL, json={"id_usuario": "USUARIO.TESTE2", "senha": "@Autlog122"})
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
        "EXCLUIR_URL": EXCLUIR_URL,
        "CONSULTAR_URL": CONSULTAR_URL,
        "ALTERAR_URL": ALTERAR_URL,
        "ALTERA_SENHA_URL": ALTERA_SENHA_URL,
        "CONSULTAR_USUARIOS_URL": CONSULTAR_USUARIOS_URL
    }
        
def test_deve_salvar_um_usuario_e_excluir(inicial):
    auth = inicial["auth"]
    SALVAR_URL = inicial["SALVAR_URL"]
    EXCLUIR_URL = inicial["EXCLUIR_URL"]
    payload = {
        "id": "USUARIO.APITESTE",
        "nome": "Usuario API Teste",
        "email": "usuario.apiteste@teste.com",
        "senha": "@Teste123",
        "altera_senha": True,
        "ponto_padrao": None,
        "separador": False,
        "conferente": False,
        "ativo": True
    }
    res = requests.post(SALVAR_URL, json=payload, headers=auth)
    res_ex = requests.post(EXCLUIR_URL, json={"id_usuario": "USUARIO.APITESTE"}, headers=auth)
    data = res.json()
    data_ex = res_ex.json()
    assert res.status_code == 200
    assert data["status"] == True
    assert res_ex.status_code == 200
    assert data_ex["status"] == True

def test_nao_deve_salvar_um_usuario_sem_permissao(inicial):
    auth2 = inicial["auth2"]
    SALVAR_URL = inicial["SALVAR_URL"]
    payload = {
        "id": "USUARIO.APITESTE",
        "nome": "Usuario API Teste",
        "email": "usuario.apiteste@teste.com",
        "senha": "@Teste123",
        "altera_senha": True,
        "ponto_padrao": None,
        "separador": False,
        "conferente": False,
        "ativo": True
    }
    res = requests.post(SALVAR_URL, json=payload, headers=auth2)
    data = res.json()
    assert res.status_code == 403
    assert data["msg"] == "Acesso não autorizado"

def test_deve_consultar_um_usuario(inicial):
    auth = inicial["auth"]
    SALVAR_URL = inicial["SALVAR_URL"]
    CONSULTAR_URL = inicial["CONSULTAR_URL"]
    EXCLUIR_URL = inicial["EXCLUIR_URL"]
    payload = {
        "id": "USUARIO.APITESTE",
        "nome": "Usuario API Teste",
        "email": "usuario.apiteste@teste.com",
        "senha": "@Teste123",
        "altera_senha": True,
        "ponto_padrao": None,
        "separador": False,
        "conferente": False,
        "ativo": True
    }
    requests.post(SALVAR_URL, json=payload, headers=auth)
    res = requests.post(CONSULTAR_URL, json={"id_usuario": "USUARIO.APITESTE"}, headers=auth)
    requests.post(EXCLUIR_URL, json={"id_usuario": "USUARIO.APITESTE"}, headers=auth)
    data = res.json()
    assert res.status_code == 200
    assert data["usuario"]["id"] == "USUARIO.APITESTE"
    
def test_nao_deve_consultar_um_usuario_inexistente(inicial):
    auth = inicial["auth"]
    CONSULTAR_URL = inicial["CONSULTAR_URL"]
    res = requests.post(CONSULTAR_URL, json={"id_usuario": "USUARIO.APITESTE"}, headers=auth)
    data = res.json()
    assert res.status_code == 200
    assert data["usuario"] is None

def test_nao_deve_consultar_um_usuario_sem_permissao(inicial):
    auth2 = inicial["auth2"]
    CONSULTAR_URL = inicial["CONSULTAR_URL"]
    res = requests.post(CONSULTAR_URL, json={"id_usuario": "USUARIO.APITESTE"}, headers=auth2)
    data = res.json()
    assert res.status_code == 403
    assert data["msg"] == "Acesso não autorizado"

def test_deve_alterar_um_usuario(inicial):
    auth = inicial["auth"]
    SALVAR_URL = inicial["SALVAR_URL"]
    ALTERAR_URL = inicial["ALTERAR_URL"]
    CONSULTAR_URL = inicial["CONSULTAR_URL"]
    EXCLUIR_URL = inicial["EXCLUIR_URL"]
    payload = {
        "id": "USUARIO.APITESTE",
        "nome": "Usuario API Teste",
        "email": "usuario.apiteste@teste.com",
        "senha": "@Teste123",
        "altera_senha": True,
        "ponto_padrao": None,
        "separador": False,
        "conferente": False,
        "ativo": True
    }
    requests.post(SALVAR_URL, json=payload, headers=auth)
    payload["ativo"] = False
    payload["nome"] = "Usuario API Teste Alterado"
    res = requests.post(ALTERAR_URL, json=payload, headers=auth)
    data = res.json()
    res2 = requests.post(CONSULTAR_URL, json={"id_usuario": "USUARIO.APITESTE"}, headers=auth)
    us_alterado = res2.json()
    requests.post(EXCLUIR_URL, json={"id_usuario": "USUARIO.APITESTE"}, headers=auth)
    assert res.status_code == 200
    assert data["status"] == True
    assert us_alterado["usuario"]["ativo"] == False
    assert us_alterado["usuario"]["nome"] == "Usuario API Teste Alterado"

def test_nao_deve_alterar_um_usuario_inexistente(inicial):
    auth = inicial["auth"]
    ALTERAR_URL = inicial["ALTERAR_URL"]
    payload = {
        "id": "USUARIO.APITESTE",
        "nome": "Usuario API Teste",
        "email": "usuario.apiteste@teste.com",
        "altera_senha": True,
        "ponto_padrao": None,
        "separador": False,
        "conferente": False,
        "ativo": True
    }
    res = requests.post(ALTERAR_URL, json=payload, headers=auth)
    data = res.json()
    assert res.status_code == 200
    assert data["status"] == False

def test_deve_alterar_a_senha_de_um_usuario(inicial):
    auth = inicial["auth"]
    ALTERA_SENHA_URL = inicial["ALTERA_SENHA_URL"]
    SALVAR_URL = inicial["SALVAR_URL"]
    EXCLUIR_URL = inicial["EXCLUIR_URL"]
    payload = {
        "id": "USUARIO.APITESTE",
        "nome": "Usuario API Teste",
        "email": "usuario.apiteste@teste.com",
        "senha": "@Teste123",
        "altera_senha": True,
        "ponto_padrao": None,
        "separador": False,
        "conferente": False,
        "ativo": True
    }
    requests.post(SALVAR_URL, json=payload, headers=auth)
    res = requests.post(ALTERA_SENHA_URL, json={"id_usuario": "USUARIO.APITESTE", "nova_senha": "@Teste124" }, headers=auth)
    requests.post(EXCLUIR_URL, json={"id_usuario": "USUARIO.APITESTE"}, headers=auth)
    data = res.json()
    assert res.status_code == 200
    assert data["status"] == True

def test_deve_consultar_varios_usuarios(inicial):
    auth = inicial["auth"]
    CONSULTAR_USUARIOS_URL = inicial["CONSULTAR_USUARIOS_URL"]
    res = requests.post(CONSULTAR_USUARIOS_URL, json={}, headers=auth)
    assert res.status_code == 200