import requests  # type: ignore
import pytest
from src.domain.auth.auth_dto_database import AuthDTODataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


@pytest.fixture(scope="module")
def inicial():
    BASE_URL = "http://localhost:5000"
    LOGIN_URL = BASE_URL + "/login"
    REFRESH_URL = BASE_URL + "/refresh_access"
    ALTERA_SENHA_URL = BASE_URL + "/altera_senha"
    USUARIO_ACESSOS_URL = BASE_URL + "/usuario_acessos"
    RECUPERA_SENHA_URL = BASE_URL + "/recupera_senha_token"
    VALIDA_TOKEN_SENHA_URL = BASE_URL + "/valida_token_senha"
    ALTERA_SENHA_TOKEN = BASE_URL + "/altera_senha_token"

    try:
        requests.get(BASE_URL)
    except Exception:
        pytest.skip("Precisa de servidor HTTP", allow_module_level=True)
    return {
        "BASE_URL": BASE_URL,
        "LOGIN_URL": LOGIN_URL,
        "REFRESH_URL": REFRESH_URL,
        "ALTERA_SENHA_URL": ALTERA_SENHA_URL,
        "USUARIO_ACESSOS_URL": USUARIO_ACESSOS_URL,
        "RECUPERA_SENHA_URL": RECUPERA_SENHA_URL,
        "VALIDA_TOKEN_SENHA_URL": VALIDA_TOKEN_SENHA_URL,
        "ALTERA_SENHA_TOKEN": ALTERA_SENHA_TOKEN,
    }


def test_deve_fazer_um_login(inicial):
    LOGIN_URL = inicial["LOGIN_URL"]
    payload = {"id_usuario": "SISTEMA", "senha": "@Autlog124"}
    res = requests.post(url=LOGIN_URL, json=payload)
    data = res.json()
    assert res.status_code == 200
    assert data.get("acesso") is True


def test_nao_deve_fazer_um_login_com_credenciais_incorretas(inicial):
    LOGIN_URL = inicial["LOGIN_URL"]
    payload = {"id_usuario": "USUARIO.FAKE", "senha": "@Autlog124"}
    res = requests.post(LOGIN_URL, json=payload)
    data = res.json()
    assert res.status_code == 401
    assert data.get("acesso") is False


def test_deve_atualizar_os_tokens_de_acesso(inicial):
    LOGIN_URL = inicial["LOGIN_URL"]
    REFRESH_URL = inicial["REFRESH_URL"]
    payload = {"id_usuario": "SISTEMA", "senha": "@Autlog124"}
    res = requests.post(url=LOGIN_URL, json=payload)
    data = res.json()
    refresh_token = data["refresh_token"]
    auth = {"Authorization": f"Bearer {refresh_token}"}
    res = requests.post(REFRESH_URL, json={}, headers=auth)
    data = res.json()
    assert res.status_code == 200
    assert data.get("access_token") is not None
    assert data.get("refresh_token") is not None


def test_nao_deve_atualizar_os_tokens_de_acesso_com_token_expirado_ou_invalido(inicial):
    REFRESH_URL = inicial["REFRESH_URL"]
    auth = {"Authorization": "Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJodHRwczovL21hdHJpei5hdXRsb2cuY29tLmJyIiwiYXVkIjoiQVVUTE9HIEVSUCIsImlhdCI6MTY4NTQ2ODU5Ny42Mzc3MTMsImV4cCI6MTY4NTUwNDU5Ny42Mzc3MTMsInN1YiI6IkxVSVouRklPUklOREkiLCJyZWZyZXNoIjp0cnVlfQ.HX1ofgOUI-HIRmwSs6EODnanGCQPBKpD1sWXNh2qE2TzTA-QmETs-nfoMaT4ldmEikPiLAfuwf0Od674PfY_HX49YDD5x7EZctsBES-naZ6e-mcqjE_GEbaAdMsUMFpcucGILjoBaigFvVNlrjP2i8ecccRKz0qDH2zB5UyP_pk"}
    res = requests.post(REFRESH_URL, json={}, headers=auth)
    data = res.json()
    assert res.status_code == 400
    assert data.get("msg") == "Acesso não autorizado"


def test_deve_alterar_a_senha_de_um_usuario(inicial):
    ALTERA_SENHA_URL = inicial["ALTERA_SENHA_URL"]
    payload1 = {"id_usuario": "SISTEMA", "senha": "@Autlog124", "nova_senha": "@Autlog125"}
    payload2 = {"id_usuario": "SISTEMA", "senha": "@Autlog125", "nova_senha": "@Autlog126"}
    payload3 = {"id_usuario": "SISTEMA", "senha": "@Autlog126", "nova_senha": "@Autlog124"}
    res1 = requests.post(ALTERA_SENHA_URL, json=payload1)
    res2 = requests.post(ALTERA_SENHA_URL, json=payload2)
    res3 = requests.post(ALTERA_SENHA_URL, json=payload3)
    data1 = res1.json()
    data2 = res2.json()
    data3 = res3.json()
    assert res1.status_code == 200
    assert res2.status_code == 200
    assert res3.status_code == 200
    assert data1.get("status") is True
    assert data2.get("status") is True
    assert data3.get("status") is True


def test_nao_deve_alterar_a_senha_de_um_usuario_incorreto(inicial):
    ALTERA_SENHA_URL = inicial["ALTERA_SENHA_URL"]
    payload = {"id_usuario": "USUARIO.FAKE", "senha": "@Autlog124", "nova_senha": "@Autlog125"}
    res = requests.post(ALTERA_SENHA_URL, json=payload)
    data = res.json()
    assert res.status_code == 400
    assert data.get("status") is False


def test_deve_consultar_os_acessos_de_um_usuario(inicial):
    LOGIN_URL = inicial["LOGIN_URL"]
    USUARIO_ACESSOS_URL = inicial["USUARIO_ACESSOS_URL"]
    payload = {"id_usuario": "SISTEMA", "senha": "@Autlog124"}
    res = requests.post(url=LOGIN_URL, json=payload)
    data = res.json()
    access_token = data["access_token"]
    auth = {"Authorization": f"Bearer {access_token}"}
    payload = {"id_usuario": "SISTEMA"}
    res = requests.post(USUARIO_ACESSOS_URL, json=payload, headers=auth)
    data = res.json()
    assert res.status_code == 200
    assert data["acessos"]["CODIGO_US"] == "SISTEMA"


def test_nao_deve_consultar_os_acessos_de_um_usuario_incorreto(inicial):
    LOGIN_URL = inicial["LOGIN_URL"]
    USUARIO_ACESSOS_URL = inicial["USUARIO_ACESSOS_URL"]
    payload = {"id_usuario": "SISTEMA", "senha": "@Autlog124"}
    res = requests.post(url=LOGIN_URL, json=payload)
    data = res.json()
    access_token = data["access_token"]
    auth = {"Authorization": f"Bearer {access_token}"}
    payload = {"id_usuario": "USUARIO.FAKE"}
    res = requests.post(USUARIO_ACESSOS_URL, json=payload, headers=auth)
    data = res.json()
    assert res.status_code == 200
    assert data["acessos"] is None


def test_deve_gerar_um_token_de_recuperacao_de_senha(inicial):
    URL = inicial['RECUPERA_SENHA_URL']
    payload = {"id_usuario": "SISTEMA"}
    res = requests.post(url=URL, json=payload)
    data = res.json()
    assert res.status_code == 200
    assert data["msg"] == "Token enviado com sucesso"


def test_deve_validar_um_token_de_recuperacao_de_senha(inicial):
    URL = inicial['VALIDA_TOKEN_SENHA_URL']
    connection = PyodbcConnection()
    auth_dto_data_base = AuthDTODataBase(connection)
    token = auth_dto_data_base.gera_token_recupera_senha('SISTEMA', '192.168.0.0')
    res = requests.post(url=URL, json={"id_usuario": "SISTEMA", "token": token})
    data = res.json()
    assert res.status_code == 200
    assert data["msg"] == "Token validado"


def test_nao_deve_validar_um_token_de_recuperacao_de_senha(inicial):
    URL = inicial['VALIDA_TOKEN_SENHA_URL']
    res = requests.post(url=URL, json={"id_usuario": "SISTEMA", "token": "123456"})
    data = res.json()
    assert res.status_code == 400
    assert data["msg"] == "Token inválido"

def test_deve_executar_alterar_senha_token_retornar_status_200(inicial):
    URL = inicial["ALTERA_SENHA_TOKEN"]
    res = requests.post(url=URL, json={"id_usuario": "SISTEMA2", "nova_senha": "@Autlog555"})
    requests.post(url=URL, json={"id_usuario": "SISTEMA2", "nova_senha": "@Autlog123"})
    requests.post(url=URL, json={"id_usuario": "SISTEMA2", "nova_senha": "@Autlog122"})
    assert res.status_code == 200

def test_deve_executar_alterar_senha_token_retornar_status_400(inicial):
    URL = inicial["ALTERA_SENHA_TOKEN"]
    res = requests.post(url=URL, json={"id_usuario": "INVALIDO", "nova_senha": "@Autlog555"})
    assert res.status_code == 400

def test_deve_executar_alterar_senha_token_retornar_status_415(inicial):
    URL = inicial["ALTERA_SENHA_TOKEN"]
    res = requests.post(url=URL, json={"id": "INVALIDO", "senha": "@Autlog555"})
    assert res.status_code == 415