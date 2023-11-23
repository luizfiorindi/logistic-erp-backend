import pytest
import requests # type: ignore
from src.domain.financeiro.bancos.banco_repository_database import BancoRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection



BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"
SALVAR_URL = BASE_URL + "/financeiro/banco/salvar"
ALTERAR_URL = BASE_URL + "/financeiro/banco/alterar"
CONSULTAR_URL = BASE_URL + "/financeiro/banco/consultar"
CONSULTAR_VARIOS_URL = BASE_URL + "/financeiro/banco/consultar_varios"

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
        connection = PyodbcConnection()
        repository = BancoRepositoryDataBase(connection)
        res = requests.post(LOGIN_URL, json={"id_usuario": "SISTEMA", "senha": "@Autlog124"})
        res2 = requests.post(LOGIN_URL, json={"id_usuario": "SISTEMA2", "senha": "@Autlog122"})
        data = res.json()
        data2 = res2.json()
        access_token = data["access_token"]
        access_token2 = data2["access_token"]
        auth = {"Authorization": f"Bearer {access_token}"}
        auth2 = {"Authorization": f"Bearer {access_token2}"}
        return [auth, auth2, repository]

def test_deve_salvar_um_banco(initial):
    auth = initial[0]
    repository = initial[2]
    payload = {"id": 0, "nome": "Teste Banco", "ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    if repository:
        repository.excluir(0)
    assert output.status_code == 200

def test_nao_deve_salvar_um_banco_para_usuario_sem_acesso(initial):
    auth2 = initial[1]
    payload = {"id": 0, "nome": "Teste Banco", "ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_salvar_um_banco_com_dados_incorretos(initial):
    auth = initial[0]
    payload = {"ativo": False}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_salvar_um_banco_ja_cadastrado(initial):
    auth = initial[0]
    payload = {"id": 1, "nome": "Teste Banco", "ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert output.status_code == 400

def test_deve_alterar_um_banco(initial):
    auth = initial[0]
    repository = initial[2]
    payload = {"id": 0, "nome": "Teste Banco", "ativo": True}
    payload2 = {"id": 0, "nome": "Teste Banco", "ativo": False}
    requests.post(SALVAR_URL, json=payload, headers=auth)
    output = requests.post(ALTERAR_URL, json=payload2, headers=auth)
    if repository:
        repository.excluir(0)
    assert output.status_code == 200

def test_nao_deve_alterar_um_banco_com_usuario_sem_acesso(initial):
    auth2 = initial[1]
    payload = {"id": 0, "nome": "Teste Banco", "ativo": True}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_alterar_um_banco_com_dados_incorretos(initial):
    auth = initial[0]
    payload = {"ativo": True}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_deve_consultar_um_banco(initial):
    auth = initial[0]
    payload = {"id": 1}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    data = output.json()
    assert output.status_code == 200
    assert data["id"] == 1

def test_nao_deve_consultar_um_banco_com_usuario_sem_acesso(initial):
    auth2 = initial[1]
    payload = {"id": 1}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_consultar_um_banco_com_dados_incorretos(initial):
    auth = initial[0]
    payload = {}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_consultar_um_banco_inexistente(initial):
    auth = initial[0]
    payload = {"id": 0}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert output.status_code == 404

def test_deve_consultar_varios_bancos(initial):
    auth = initial[0]
    payload = {}
    output = requests.post(CONSULTAR_VARIOS_URL, json=payload, headers=auth)
    data = output.json()
    assert output.status_code == 200
    assert data.get("bancos") is not None
    assert data["bancos"][0].get("id") is not None
    assert data["bancos"][0].get("nome") is not None
    assert data["bancos"][0].get("ativo") is not None

def test_nao_deve_consultar_varios_bancos_com_usuario_sem_acesso(initial):
    auth2 = initial[1]
    payload = {}
    output = requests.post(CONSULTAR_VARIOS_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_consultar_varios_bancos_com_dados_incorretos(initial):
    auth = initial[0]
    output = requests.post(CONSULTAR_VARIOS_URL, headers=auth)
    assert output.status_code == 415