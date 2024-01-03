import pytest
import requests # type:ignore
from src.domain.financeiro.centro_custo.centro_custo_repository import CentroCustoRepository
from src.domain.financeiro.centro_custo.centro_custo_repository_database import CentroCustoRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"
SALVAR_URL = BASE_URL + "/financeiro/centro_custo/salvar"
CONSULTAR_VARIOS_URL = BASE_URL + "/financeiro/centro_custo/consultar_varios"
ALTERAR_URL = BASE_URL + "/financeiro/centro_custo/alterar"
CONSULTAR_URL = BASE_URL + "/financeiro/centro_custo/consultar"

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
        repository = CentroCustoRepositoryDataBase(connection)
        res = requests.post(LOGIN_URL, json={"id_usuario": "SISTEMA", "senha": "@Autlog124"})
        res2 = requests.post(LOGIN_URL, json={"id_usuario": "SISTEMA2", "senha": "@Autlog122"})
        data = res.json()
        data2 = res2.json()
        access_token = data["access_token"]
        access_token2 = data2["access_token"]
        auth = {"Authorization": f"Bearer {access_token}"}
        auth2 = {"Authorization": f"Bearer {access_token2}"}
        return [auth, auth2, repository]
    
def excluir_cc(repository: CentroCustoRepository, descricao:str):
    output = repository.consultar_varios()
    if output is None:
        return
    for cc in output:
        if cc.descricao == descricao:
            repository.excluir(cc)

def test_deve_salvar_um_centro_de_custo(initial):
    auth = initial[0]
    repository = initial[2]
    payload = {"descricao": "Centro Teste", "ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    excluir_cc(repository, "Centro Teste")
    assert output.status_code == 200

def test_nao_deve_salvar_um_centro_de_custo_com_usuario_sem_permissao(initial):
    auth2 = initial[1]
    payload = {"descricao": "Centro Teste", "ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_salvar_um_centro_de_custo_com_parametros_incorretos(initial):
    auth = initial[0]
    payload = {"ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_salvar_um_centro_de_custo_com_dados_invalidos(initial):
    auth = initial[0]
    payload = {"descricao": "", "ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert output.status_code == 400

def test_deve_consultar_varios_centros_de_custo(initial):
    auth = initial[0]
    output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth)
    json = output.json()
    ccs = json["centros_custo"]
    assert output.status_code == 200
    assert isinstance(ccs[0]["ativo"], bool)

def test_nao_deve_consultar_varios_centros_de_custo_com_usuario_sem_permissao(initial):
    auth2 = initial[1]
    output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth2)
    assert output.status_code == 403

def test_deve_alterar_um_centro_de_custo(initial):
    auth = initial[0]
    repository = initial[2]
    payload = {"descricao": "Centro Teste", "ativo": True}
    requests.post(SALVAR_URL, json=payload, headers=auth)
    output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth)
    json = output.json()
    ccs = json["centros_custo"]
    new_cc = None
    for cc in ccs:
        if cc["descricao"] == "Centro Teste":
            new_cc = {
                      "id": cc["id"],
                      "descricao": cc["descricao"],
                      "ativo": False,
                     }
    if new_cc is None:
        assert False
    output = requests.post(ALTERAR_URL, json=new_cc, headers=auth)
    excluir_cc(repository, "Centro Teste")
    assert output.status_code == 200

def test_nao_deve_alterar_um_centro_de_custo_com_usuario_sem_permissao(initial):
    auth2 = initial[1]
    payload = {"id": -1, "descricao": "Centro Teste", "ativo": True}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_alterar_um_centro_de_custo_com_parametros_incorretos(initial):
    auth = initial[0]
    payload = {"descricao": "Centro Teste", "ativo": True}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_alterar_um_centro_de_custo_nao_cadastrado(initial):
    auth = initial[0]
    payload = {"id": -1, "descricao": "Centro Teste", "ativo": True}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert output.status_code == 400

def test_deve_consultar_um_centro_de_custo(initial):
    auth = initial[0]
    payload = {"id": 1}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    cc = output.json()
    assert output.status_code == 200
    assert isinstance(cc["id"], int)
    assert isinstance(cc["descricao"], str)
    assert isinstance(cc["ativo"], bool)

def test_nao_deve_consultar_um_centro_de_custo_com_usuario_sem_permissao(initial):
    auth2 = initial[1]
    payload = {"id": 1}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_consultar_um_centro_de_custo_com_parametros_incorretos(initial):
    auth = initial[0]
    payload = {}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_consultar_um_centro_de_custo_nao_cadastrado(initial):
    auth = initial[0]
    payload = {"id": -1}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert output.status_code == 404