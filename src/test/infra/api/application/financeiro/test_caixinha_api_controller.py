import pytest
import requests # type:ignore
from typing import TypedDict
from src.domain.financeiro.caixinha.caixinha_repository import CaixinhaRepository
from src.domain.financeiro.caixinha.caixinha_repository_database import CaixinhaRepositoryDataBase
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha import CategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository import CategoriaCaixinhaRepository
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository_database import CategoriaCaixinhaRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


Initial = TypedDict("Initial", {
    "auth":dict,
    "auth2":dict,
    "repository_ct":CategoriaCaixinhaRepository,
    "repository_cx":CaixinhaRepository
})

BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"
SALVAR_URL = BASE_URL + "/financeiro/caixinha/salvar"
ALTERAR_URL = BASE_URL + "/financeiro/caixinha/alterar"
EXCLUIR_URL = BASE_URL + "/financeiro/caixinha/excluir"
CONSULTAR_URL = BASE_URL + "/financeiro/caixinha/consultar"
EXPORTAR_URL = BASE_URL + "/financeiro/caixinha/exportar_xls"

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
        repository_ct = CategoriaCaixinhaRepositoryDataBase(connection)
        repository_cx = CaixinhaRepositoryDataBase(connection)
        res = requests.post(LOGIN_URL, json={"id_usuario": "SISTEMA", "senha": "@Autlog124"})
        res2 = requests.post(LOGIN_URL, json={"id_usuario": "SISTEMA2", "senha": "@Autlog122"})
        data = res.json()
        data2 = res2.json()
        access_token = data["access_token"]
        access_token2 = data2["access_token"]
        auth = {"Authorization": f"Bearer {access_token}"}
        auth2 = {"Authorization": f"Bearer {access_token2}"}
        return Initial({
            "auth": auth,
            "auth2": auth2,
            "repository_ct": repository_ct,
            "repository_cx": repository_cx
        })

@pytest.fixture(scope="module")
def get_categoria(initial):
    repository = initial["repository_ct"]
    categoria = CategoriaCaixinha(-1, "categoria teste", True, "SISTEMA")
    repository.salvar(categoria)
    con_categoria = repository.consultar(-1, categoria.descricao)
    if con_categoria is None:
        return
    yield con_categoria.id
    repository.excluir(con_categoria.id)
   
def excluir(desc:str, 
            id_categoria:int,
            repository:CaixinhaRepository
           ) -> None:
    caixinha = repository.consultar_varios(id_categoria)
    if caixinha is None:
        return
    for cx in caixinha:
        if cx.descricao == desc.upper():
            repository.excluir(cx.id)

def get_caixinha(desc:str, repository:CaixinhaRepository, id_categoria:int):
    caixinhas = repository.consultar_varios(id_categoria)
    if caixinhas is None:
        return None
    for caixinha in caixinhas:
        if caixinha.descricao == desc.upper():
            return caixinha
    return None

def test_deve_salvar_um_caixinha(initial, get_categoria):
    auth = initial["auth"]
    repository = initial["repository_cx"]
    id_categoria = get_categoria
    payload = {
        "descricao": "caixinha teste", 
        "valor": 10.50,
        "tipo": "C",
        "data": "2024-01-12",
        "id_categoria": id_categoria,
    }
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    excluir(payload["descricao"], id_categoria, repository)
    assert output.status_code == 200

def test_nao_deve_salvar_um_caixinha_com_usuario_sem_permissao(initial):
    auth2 = initial["auth2"]
    payload = {
        "descricao": "caixinha teste", 
        "valor": 10.50,
        "tipo": "C",
        "data": "2024-01-12",
        "id_categoria": 0,
    }
    output = requests.post(SALVAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_salvar_um_caixinha_com_parametros_incorretos(initial):
    auth = initial["auth"]
    payload = {
        "descricao": "caixinha teste", 
        "tipo": "C",
        "data": "2024-01-12",
        "id_categoria": 0,
    }
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_salvar_um_caixinha_com_parametros_invalidos(initial):
    auth = initial["auth"]
    payload = {
        "descricao": "", 
        "valor": 10.50,
        "tipo": "C",
        "data": "2024-01-12",
        "id_categoria": 0,
    }
    output = requests.post(SALVAR_URL, json=payload, headers=auth)
    assert output.status_code == 400

def test_deve_alterar_um_caixinha(initial, get_categoria):
    auth = initial["auth"]
    repository = initial["repository_cx"]
    id_categoria = get_categoria
    payload_salvar = {
        "descricao": "caixinha teste", 
        "valor": 10.50,
        "tipo": "C",
        "data": "2024-01-12",
        "id_categoria": id_categoria,
    }
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    caixinha =  get_caixinha(payload_salvar["descricao"], repository, id_categoria)
    if caixinha is None:
        assert False
    payload = {
        "id": caixinha.id,
        "descricao": "caixinha teste alterado",
        "valor": 11.50,
        "tipo": "D",
        "data": "2024-01-15",
        "id_categoria": id_categoria,
    }
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    excluir(payload["descricao"], id_categoria, repository)
    assert output.status_code == 200

def test_nao_deve_alterar_um_caixinha_com_usuario_sem_permissao(initial):
    auth2 = initial["auth2"]
    payload = {
        "id": 0,
        "descricao": "caixinha teste alterado",
        "valor": 11.50,
        "tipo": "D",
        "data": "2024-01-15",
        "id_categoria": 0,
    }
    output = requests.post(ALTERAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_alterar_um_caixinha_com_parametros_incorretos(initial):
    auth = initial["auth"]
    payload = {
        "descricao": "caixinha teste alterado",
        "valor": 11.50,
        "tipo": "D",
        "data": "2024-01-15",
        "id_categoria": 0,
    }
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_alterar_um_caixinha_nao_cadastrado(initial):
    auth = initial["auth"]
    payload = {
        "id": 0,
        "descricao": "caixinha teste alterado",
        "valor": 11.50,
        "tipo": "D",
        "data": "2024-01-15",
        "id_categoria": 0,
    }
    output = requests.post(ALTERAR_URL, json=payload, headers=auth)
    assert output.status_code == 400

def test_deve_excluir_um_caixinha(initial, get_categoria):
    auth = initial["auth"]
    repository = initial["repository_cx"]
    id_categoria = get_categoria
    payload_salvar = {
        "descricao": "caixinha teste", 
        "valor": 10.50,
        "tipo": "C",
        "data": "2024-01-12",
        "id_categoria": id_categoria,
    }
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    caixinha =  get_caixinha(payload_salvar["descricao"], repository, id_categoria)
    if caixinha is None:
        assert False
    payload = {"id": caixinha.id}
    output = requests.post(EXCLUIR_URL, json=payload, headers=auth)
    assert output.status_code == 200
    
def test_nao_deve_excluir_um_caixinha_com_usuario_sem_permissao(initial):
    auth2 = initial["auth2"]
    payload = {"id": 0}
    output = requests.post(EXCLUIR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_excluir_um_caixinha_com_parametros_incorretos(initial):
    auth = initial["auth"]
    payload = {"id_not": 0}
    output = requests.post(EXCLUIR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_excluir_um_caixinha_nao_cadastrado(initial):
    auth = initial["auth"]
    payload = {"id": 0}
    output = requests.post(EXCLUIR_URL, json=payload, headers=auth)
    assert output.status_code == 400

def test_deve_consultar_varios_caixinhas_por_periodo_e_geral(initial, get_categoria):
    auth = initial["auth"]
    repository = initial["repository_cx"]
    id_categoria = get_categoria
    payload_salvar = {
        "descricao": "caixinha teste", 
        "valor": 10.50,
        "tipo": "C",
        "data": "2024-01-12",
        "id_categoria": id_categoria,
    }
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    payload_salvar["data"] = "2024-01-13"
    payload_salvar["valor"] = 11.50
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    payload_salvar["data"] = "2024-01-14"
    payload_salvar["tipo"] = "D"
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    payload_salvar["data"] = "2024-01-15"
    payload_salvar["valor"] = 5.50
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    payload = {
      "id_categoria": id_categoria, 
      "tipo": "G", 
      "data_ini": "2024-01-12", 
      "data_fim": "2024-01-15T23:59:59", 
      "descricao": ""
    }
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    excluir(payload_salvar["descricao"], id_categoria, repository)
    json = output.json()
    assert output.status_code == 200
    saldo = json["saldo"]
    creditos = json["creditos"]
    debitos = json["debitos"]
    assert isinstance(saldo, float)
    assert isinstance(creditos, list)
    assert isinstance(debitos, list)
    assert len(creditos) == 2
    assert len(debitos) == 2

def test_deve_consultar_varios_caixinhas_por_periodo_e_creditos(initial, get_categoria):
    auth = initial["auth"]
    repository = initial["repository_cx"]
    id_categoria = get_categoria
    payload_salvar = {
        "descricao": "caixinha teste", 
        "valor": 10.50,
        "tipo": "C",
        "data": "2024-01-12",
        "id_categoria": id_categoria,
    }
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    payload_salvar["data"] = "2024-01-13"
    payload_salvar["valor"] = 11.50
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    payload_salvar["data"] = "2024-01-14"
    payload_salvar["tipo"] = "D"
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    payload_salvar["data"] = "2024-01-15"
    payload_salvar["valor"] = 5.50
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    payload = {
      "id_categoria": id_categoria, 
      "tipo": "C", 
      "data_ini": "2024-01-12", 
      "data_fim": "2024-01-15T23:59:59", 
      "descricao": ""
    }
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    excluir(payload_salvar["descricao"], id_categoria, repository)
    json = output.json()
    assert output.status_code == 200
    saldo = json["saldo"]
    creditos = json["creditos"]
    debitos = json["debitos"]
    assert isinstance(saldo, float)
    assert isinstance(creditos, list)
    assert isinstance(debitos, list)
    assert len(creditos) == 2
    assert len(debitos) == 0

def test_deve_consultar_varios_caixinhas_por_periodo_e_debitos(initial, get_categoria):
    auth = initial["auth"]
    repository = initial["repository_cx"]
    id_categoria = get_categoria
    payload_salvar = {
        "descricao": "caixinha teste", 
        "valor": 10.50,
        "tipo": "C",
        "data": "2024-01-12",
        "id_categoria": id_categoria,
    }
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    payload_salvar["data"] = "2024-01-13"
    payload_salvar["valor"] = 11.50
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    payload_salvar["data"] = "2024-01-14"
    payload_salvar["tipo"] = "D"
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    payload_salvar["data"] = "2024-01-15"
    payload_salvar["valor"] = 5.50
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    payload = {
      "id_categoria": id_categoria, 
      "tipo": "D", 
      "data_ini": "2024-01-12", 
      "data_fim": "2024-01-15T23:59:59", 
      "descricao": ""
    }
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    excluir(payload_salvar["descricao"], id_categoria, repository)
    json = output.json()
    assert output.status_code == 200
    saldo = json["saldo"]
    creditos = json["creditos"]
    debitos = json["debitos"]
    assert isinstance(saldo, float)
    assert isinstance(creditos, list)
    assert isinstance(debitos, list)
    assert len(creditos) == 0
    assert len(debitos) == 2

def test_deve_consultar_varios_caixinhas_por_periodo_e_descricao(initial, get_categoria):
    auth = initial["auth"]
    repository = initial["repository_cx"]
    id_categoria = get_categoria
    payload_salvar = {
        "descricao": "caixinha teste", 
        "valor": 10.50,
        "tipo": "C",
        "data": "2024-01-12",
        "id_categoria": id_categoria,
    }
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    payload_salvar["data"] = "2024-01-13"
    payload_salvar["valor"] = 11.50
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    payload_salvar["data"] = "2024-01-14"
    payload_salvar["tipo"] = "D"
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    payload_salvar["data"] = "2024-01-15"
    payload_salvar["valor"] = 5.50
    requests.post(SALVAR_URL, json=payload_salvar, headers=auth)
    payload = {
      "id_categoria": id_categoria, 
      "tipo": "G", 
      "data_ini": "2024-01-12", 
      "data_fim": "2024-01-15T23:59:59", 
      "descricao": "teste"
    }
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    excluir(payload_salvar["descricao"], id_categoria, repository)
    json = output.json()
    assert output.status_code == 200
    saldo = json["saldo"]
    creditos = json["creditos"]
    debitos = json["debitos"]
    assert isinstance(saldo, float)
    assert isinstance(creditos, list)
    assert isinstance(debitos, list)
    assert len(creditos) == 2
    assert len(debitos) == 2

def test_nao_deve_consultar_varios_caixinhas_com_usuario_sem_permissao(initial):
    auth2 = initial["auth2"]
    payload = {
      "id_categoria": 0, 
      "tipo": "G", 
      "data_ini": "2024-01-12", 
      "data_fim": "2024-01-15T23:59:59", 
      "descricao": "teste"
    }
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_consultar_varios_caixinhas_com_parametros_incorretos(initial):
    auth = initial["auth"]
    payload = {
      "id_categoria": 0,  
      "data_ini": "2024-01-12", 
      "data_fim": "2024-01-15T23:59:59", 
      "descricao": "teste"
    }
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_consultar_varios_caixinhas_nao_cadastrados(initial, get_categoria):
    auth = initial["auth"]
    id_categoria = get_categoria
    payload = {
      "id_categoria": id_categoria, 
      "tipo": "G", 
      "data_ini": "2024-01-12", 
      "data_fim": "2024-01-15T23:59:59", 
      "descricao": ""
    }
    output = requests.post(CONSULTAR_URL, json=payload, headers=auth)
    assert output.status_code == 404

def test_deve_exportar_varios_caixinhas_para_xls(initial):
    auth = initial["auth"]
    caixinha = {
        "categoria": 1, 
        "tipo": "Crédito", 
        "data": "2024-01-15", 
        "descricao": "Caixinha Teste", 
        "valor": 10.50
    }
    caixinhas = [
        caixinha,
        caixinha
    ]
    payload = {"caixinhas": caixinhas}
    output = requests.post(EXPORTAR_URL, json=payload, headers=auth)
    json = output.json()
    assert output.status_code == 200
    assert isinstance(json["link"], str)

def test_nao_deve_exportar_varios_caixinhas_para_xls_com_usuario_sem_permissao(initial):
    auth2 = initial["auth2"]
    payload = {"caixinhas": []}
    output = requests.post(EXPORTAR_URL, json=payload, headers=auth2)
    assert output.status_code == 403

def test_nao_deve_exportar_varios_caixinhas_para_xls_com_parametros_incorretos(initial):
    auth = initial["auth"]
    payload = {}
    output = requests.post(EXPORTAR_URL, json=payload, headers=auth)
    assert output.status_code == 415

def test_nao_deve_exportar_varios_caixinhas_para_xls_sem_dados(initial):
    auth = initial["auth"]
    payload = {"caixinhas": []}
    output = requests.post(EXPORTAR_URL, json=payload, headers=auth)
    assert output.status_code == 400