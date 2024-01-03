import pytest
import requests # type:ignore
from src.domain.financeiro.plano_contas.plano_contas_repository import PlanoContasRepository
from src.domain.financeiro.plano_contas.plano_contas_repository_database import PlanoContasRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"
SALVAR_URL = BASE_URL + "/financeiro/plano_contas/salvar"
CONSULTAR_VARIOS = BASE_URL + "/financeiro/plano_contas/consultar_varios"
CONSULTAR_URL = BASE_URL + "/financeiro/plano_contas/consultar"
ALTERAR_URL = BASE_URL + "/financeiro/plano_contas/alterar"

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
        repository = PlanoContasRepositoryDataBase(connection)
        res = requests.post(LOGIN_URL, json={"id_usuario": "SISTEMA", "senha": "@Autlog124"})
        res2 = requests.post(LOGIN_URL, json={"id_usuario": "SISTEMA2", "senha": "@Autlog122"})
        data = res.json()
        data2 = res2.json()
        access_token = data["access_token"]
        access_token2 = data2["access_token"]
        auth = {"Authorization": f"Bearer {access_token}"}
        auth2 = {"Authorization": f"Bearer {access_token2}"}
        return [auth, auth2, repository]

def excluir(descricao:str, repository:PlanoContasRepository):
    plano_contas = repository.consultar_varios()
    if plano_contas is None:
        return
    for pc in plano_contas:
        if pc.descricao == descricao.upper():
            repository.excluir(pc.id)

def test_deve_salvar_um_plano_de_contas(initial):
    auth = initial[0]
    repository = initial[2]
    payload = {"id_centro_custo": 1, "descricao": "Plano teste", "ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    excluir("Plano teste", repository)
    assert output.status_code == 200

def test_nao_deve_salvar_um_plano_de_contas_com_usuario_sem_permissao(initial):
    auth2 = initial[1]
    payload = {"id_centro_custo": 1, "descricao": "Plano teste", "ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_salvar_um_plano_de_contas_com_parametros_incorretos(initial):
    auth = initial[0]
    payload = {"id_centro_custo": 1, "ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_deve_consultar_varios_planos_de_contas(initial):
    auth = initial[0]
    output = requests.post(CONSULTAR_VARIOS, json={}, headers=auth)
    data = output.json()
    planos_contas = data["planos_contas"]
    assert output.status_code == 200
    assert len(planos_contas) > 0
    assert isinstance(planos_contas[0]["id"], int)
    assert isinstance(planos_contas[0]["descricao"], str)
    assert isinstance(planos_contas[0]["id_centro_custo"], int)
    assert isinstance(planos_contas[0]["ativo"], bool)

def test_nao_deve_consultar_varios_planos_de_contas_com_usuario_sem_permissao(initial):
    auth2 = initial[1]
    output = requests.post(CONSULTAR_VARIOS, json={}, headers=auth2)
    assert output.status_code == 403

def test_deve_consultar_um_plano_de_contas(initial):
    auth = initial[0]
    payload = {"id": 2}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    plano_contas = output.json()
    assert output.status_code == 200
    assert isinstance(plano_contas["id"], int)
    assert isinstance(plano_contas["descricao"], str)
    assert isinstance(plano_contas["id_centro_custo"], int)
    assert isinstance(plano_contas["ativo"], bool)

def test_nao_deve_consultar_um_plano_de_contas_com_usuario_sem_acesso(initial):
    auth2 = initial[1]
    payload = {"id": 2}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_consultar_um_plano_de_contas_com_parametros_incorretos(initial):
    auth = initial[0]
    output = requests.post(CONSULTAR_URL, json={}, headers=auth)
    assert output.status_code == 415

def test_nao_deve_consultar_um_plano_de_contas_nao_cadastrado(initial):
    auth = initial[0]
    payload = {"id": -1}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert output.status_code == 404

def test_deve_alterar_um_plano_de_contas(initial):
    auth = initial[0]
    repository = initial[2]
    payload = {"id_centro_custo": 1, "descricao": "Plano teste", "ativo": True}
    requests.post(SALVAR_URL, json=payload, headers=auth)
    output = requests.post(CONSULTAR_VARIOS, json={}, headers=auth)
    json = output.json()
    id = -1
    planos_contas = json["planos_contas"]
    for pl in planos_contas:
        if pl["descricao"] == "PLANO TESTE":
            id = pl["id"]
    payload = {"id":id, "id_centro_custo": 1, "descricao": "Plano teste", "ativo": False}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    excluir("Plano teste", repository)
    assert output.status_code == 200

def test_nao_deve_alterar_um_plano_de_contas_com_usuario_sem_permissao(initial):
    auth2 = initial[1]
    payload = {"id":-1, "id_centro_custo": 1, "descricao": "Plano teste", "ativo": False}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_alterar_um_plano_de_contas_com_parametros_incorretos(initial):
    auth = initial[0]
    payload = {"id":-1, "id_centro_custo": 1, "descricao": "Plano teste"}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_alterar_um_plano_de_contas_nao_cadastrado(initial):
    auth = initial[0]
    payload = {"id":-1, "id_centro_custo": 1, "descricao": "Plano teste", "ativo": True}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert output.status_code == 400
