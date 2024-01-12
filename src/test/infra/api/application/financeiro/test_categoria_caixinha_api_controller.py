import pytest
import requests # type:ignore
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository import CategoriaCaixinhaRepository
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository_database import CategoriaCaixinhaRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"
SALVAR_URL = BASE_URL + "/financeiro/categoria_caixinha/salvar"
ALTERAR_URL = BASE_URL + "/financeiro/categoria_caixinha/alterar"
CONSULTAR_URL = BASE_URL + "/financeiro/categoria_caixinha/consultar"
CONSULTAR_VARIOS_URL = BASE_URL + "/financeiro/categoria_caixinha/consultar_varios"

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
        repository = CategoriaCaixinhaRepositoryDataBase(connection)
        res = requests.post(LOGIN_URL, json={"id_usuario": "SISTEMA", "senha": "@Autlog124"})
        res2 = requests.post(LOGIN_URL, json={"id_usuario": "SISTEMA2", "senha": "@Autlog122"})
        data = res.json()
        data2 = res2.json()
        access_token = data["access_token"]
        access_token2 = data2["access_token"]
        auth = {"Authorization": f"Bearer {access_token}"}
        auth2 = {"Authorization": f"Bearer {access_token2}"}
        return [auth, auth2, repository]
    
def excluir_categoria(desc:str, repository:CategoriaCaixinhaRepository) -> None:
    output = repository.consultar(-1, desc.upper())
    if output is None:
        return
    repository.excluir(output.id)

def get_id_categoria(desc:str, repository:CategoriaCaixinhaRepository) -> int:
    output = repository.consultar(-1, desc.upper())
    if output is None:
        return 0
    return output.id
    
def test_deve_salvar_uma_categoria_caixinha(initial):
    auth = initial[0]
    repository = initial[2]
    payload = {"descricao": "categoria teste", "ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    excluir_categoria(payload["descricao"], repository)
    assert output.status_code == 200

def test_nao_deve_salvar_uma_categoria_caixinha_com_usuario_sem_permissao(initial):
    auth2 = initial[1]
    payload = {"descricao": "categoria teste", "ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_salvar_uma_categoria_caixinha_com_parametros_incorretos(initial):
    auth = initial[0]
    payload = {"ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_salvar_uma_categoria_caixinha_com_parametros_invalidos(initial):
    auth = initial[0]
    payload = {"descricao": "", "ativo": True}
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert output.status_code == 400

def test_deve_alterar_uma_categoria_caixinha(initial):
    auth = initial[0]
    repository = initial[2]
    payload_salvar = {"descricao": "categoria teste", "ativo": True}
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    id_categoria = get_id_categoria(payload_salvar["descricao"], repository)
    payload = {"id": id_categoria, "descricao": "categoria teste alterada", "ativo": False}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    excluir_categoria(payload["descricao"], repository)
    assert output.status_code == 200

def test_nao_deve_alterar_uma_categoria_caixinha_com_usuario_sem_permissao(initial):
    auth2 = initial[1]
    payload = {"id": 0, "descricao": "categoria teste", "ativo": False}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_alterar_uma_categoria_caixinha_com_parametros_incorretos(initial):
    auth = initial[0]
    payload = {"descricao": "categoria teste", "ativo": False}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_alterar_uma_categoria_caixinha_nao_cadastrada(initial):
    auth = initial[0]
    payload = {"id": 0, "descricao": "categoria teste alterada", "ativo": False}
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert output.status_code == 400

def test_deve_consultar_uma_categoria_caixinha(initial):
    auth = initial[0]
    repository = initial[2]
    payload_salvar = {"descricao": "categoria teste", "ativo": True}
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    id_categoria = get_id_categoria(payload_salvar["descricao"], repository)
    payload = {"id": id_categoria}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    excluir_categoria(payload_salvar["descricao"], repository)
    json = output.json()
    assert output.status_code == 200
    assert str(json["descricao"]) == str(payload_salvar["descricao"]).upper()

def test_nao_deve_consultar_uma_categoria_caixinha_com_usuario_sem_permissao(initial):
    auth2 = initial[1]
    payload = {"id": 0}
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_consultar_uma_categoria_caixinha_com_parametros_incorretos(initial):
    auth = initial[0]
    payload = {}
    ouput = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert ouput.status_code == 415

def test_nao_deve_consultar_uma_categoria_caixinha_nao_cadastrada(initial):
    auth = initial[0]
    payload = {"id": 0}
    ouput = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert ouput.status_code == 404

def test_deve_consultar_varias_categorias_caixinha(initial):
    auth = initial[0]
    repository = initial[2]
    payload_salvar = {"descricao": "categoria teste", "ativo": True}
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth)
    excluir_categoria(payload_salvar["descricao"], repository)
    excluir_categoria(payload_salvar["descricao"], repository)
    json = output.json()
    assert output.status_code == 200
    assert isinstance(json["categorias"], list)
    assert json["categorias"][0]["descricao"] == str(payload_salvar["descricao"]).upper()

def test_nao_deve_consultar_varias_categorias_caixinha_com_usuario_sem_permissao(initial):
    auth2 = initial[1]
    output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth2)
    assert output.status_code == 403
