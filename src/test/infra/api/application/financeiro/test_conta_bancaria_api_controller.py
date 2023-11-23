import pytest
import requests # type: ignore
from src.domain.financeiro.contas_bancaria.conta_bancaria_repository import ContaBancariaRepository
from src.domain.financeiro.contas_bancaria.conta_bancaria_repository_database import ContaBancariaRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"
SALVAR_URL = BASE_URL + "/financeiro/contas_bancaria/salvar"
CONSULTAR_VARIOS = BASE_URL + "/financeiro/contas_bancaria/consultar_varios"
ALTERAR_URL = BASE_URL + "/financeiro/contas_bancaria/alterar"
CONSULTAR_URL = BASE_URL + "/financeiro/contas_bancaria/consultar"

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
        repository = ContaBancariaRepositoryDataBase(connection)
        res = requests.post(LOGIN_URL, json={"id_usuario": "SISTEMA", "senha": "@Autlog124"})
        res2 = requests.post(LOGIN_URL, json={"id_usuario": "SISTEMA2", "senha": "@Autlog122"})
        data = res.json()
        data2 = res2.json()
        access_token = data["access_token"]
        access_token2 = data2["access_token"]
        auth = {"Authorization": f"Bearer {access_token}"}
        auth2 = {"Authorization": f"Bearer {access_token2}"}
        return [auth, auth2, repository]

def excluir_conta(repository: ContaBancariaRepository, descricao:str, conta:str):
    contas = repository.consultar_varios()
    if contas is not None:
        for value in contas:
            if value.descricao == descricao and value.conta == conta:
                repository.excluir(value.id)

def test_deve_salvar_uma_conta_bancaria(initial):
    auth = initial[0]
    payload = {"id_banco": 1, "descricao": "Conta de teste", "conta": "0123-9", "ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    excluir_conta(repository=initial[2], descricao="Conta de teste", conta="0123-9")
    assert output.status_code == 200

def test_nao_deve_salvar_uma_conta_bancaria_para_usuario_sem_permissao(initial):
    auth2 = initial[1]
    payload = {"id_banco": 1, "descricao": "Conta de teste", "conta": "0123-9", "ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_salvar_uma_conta_bancaria_com_dados_incorretos(initial):
    auth = initial[0]
    payload = {"id_banco": 1, "descricao": "Conta de teste", "ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_deve_consultar_varias_contas_bancaria(initial):
    auth = initial[0]
    payload1 = {"id_banco": 1, "descricao": "Conta de teste1", "conta": "0123-9", "ativo": True}
    payload2 = {"id_banco": 1, "descricao": "Conta de teste2", "conta": "0123-0", "ativo": True}
    requests.post(SALVAR_URL, json=payload1, headers=auth)
    requests.post(SALVAR_URL, json=payload2, headers=auth)
    output = requests.post(CONSULTAR_VARIOS, json={}, headers=auth)
    excluir_conta(repository=initial[2], descricao="Conta de teste1", conta="0123-9")
    excluir_conta(repository=initial[2], descricao="Conta de teste2", conta="0123-0")
    assert output.status_code == 200

def test_nao_deve_consultar_varias_contas_bancaria_com_usuario_sem_acesso(initial):
    auth2 = initial[1]
    output = requests.post(CONSULTAR_VARIOS, json={}, headers=auth2)
    assert output.status_code == 403

def test_deve_alterar_uma_conta_bancaria(initial):
    auth = initial[0]
    payload1 = {"id_banco": 1, "descricao": "Conta de teste1", "conta": "0123-9", "ativo": True}
    requests.post(SALVAR_URL, json=payload1, headers=auth)
    output1 = requests.post(CONSULTAR_VARIOS, json={}, headers=auth)
    json = output1.json()
    contas = json["contas_bancaria"]
    id = -1
    for value in contas:
        if value["descricao"] == "Conta de teste1" and value["conta"] == "0123-9":
            id = value["id"]
    payload2 = {"id": id, "id_banco": 1, "descricao": "Conta de teste1", "conta": "0123-9", "ativo": False}
    output2 = requests.post(ALTERAR_URL, json=payload2, headers=auth)
    excluir_conta(repository=initial[2], descricao="Conta de teste1", conta="0123-9")
    assert output2.status_code == 200

def test_nao_deve_alterar_uma_conta_bancaria_com_usuario_sem_acesso(initial):
    auth2 = initial[1]
    payload = {"id": -1, "id_banco": 1, "descricao": "Conta de teste1", "conta": "0123-9", "ativo": False}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_alterar_uma_conta_bancaria_com_dados_incorretos(initial):
    auth = initial[0]
    payload = {"id_banco": 1, "descricao": "Conta de teste1", "conta": "0123-9", "ativo": False}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_alterar_uma_conta_bancaria_nao_cadastrada(initial):
    auth = initial[0]
    payload = {"id": -1, "id_banco": 1, "descricao": "Conta de teste1", "conta": "0123-9", "ativo": False}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert output.status_code == 400

def test_deve_consultar_uma_conta_bancaria(initial):
    auth = initial[0]
    payload = {"id_banco": 1, "descricao": "Conta de teste1", "conta": "0123-9", "ativo": False}
    requests.post(SALVAR_URL, json=payload, headers=auth)
    output1 = requests.post(CONSULTAR_VARIOS, json=payload, headers=auth)
    json = output1.json()
    contas = json["contas_bancaria"]
    id = -1
    for value in contas:
        if value["descricao"] == "Conta de teste1" and value["conta"] == "0123-9":
            id = value["id"]
    payload2 = {"id": id}
    output2 = requests.post(CONSULTAR_URL, json=payload2, headers=auth)
    excluir_conta(repository=initial[2], descricao="Conta de teste1", conta="0123-9")
    assert output2.status_code == 200

def test_nao_deve_consultar_uma_conta_bancaria_com_usuario_sem_acesso(initial):
    auth2 = initial[1]
    payload = {"id": -1, "id_banco": 1, "descricao": "Conta de teste1", "conta": "0123-9", "ativo": False}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_consultar_uma_conta_bancaria_com_dados_incorretos(initial):
    auth = initial[0]
    payload = {"id_banco": 1, "descricao": "Conta de teste1", "conta": "0123-9", "ativo": False}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_consultar_uma_conta_bancaria_nao_cadastrada(initial):
    auth = initial[0]
    payload = {"id": -1, "id_banco": 1, "descricao": "Conta de teste1", "conta": "0123-9", "ativo": False}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert output.status_code == 404