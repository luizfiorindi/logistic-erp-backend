from typing import TypedDict

import pytest
import requests # type:ignore

from src.infra.database.pyodbc_connection import PyodbcConnection


Initial = TypedDict("Initial", {
    "auth":dict,
    "auth2":dict,
})

BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"
EXPORT_XLS_URL = BASE_URL + "/assets/export_xls/export"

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
        })
    
def test_deve_exportar_um_xls(initial:Initial):
    auth = initial["auth"]
    columns = ["col1", "col2", "col3"]
    data = [
        {"col1": "value1", "col2": "value2", "col3": "value3"},
        {"col1": "value1", "col2": "value2", "col3": "value3"},
        {"col1": "value1", "col2": "value2", "col3": "value3"},
    ]
    name = "plantest"
    json = {"data": data, "columns": columns, "name": name}
    output = requests.post(EXPORT_XLS_URL, json=json, headers=auth)
    json_output = output.json()
    assert output.status_code == 200
    assert json_output["link"] != ""

def test_nao_deve_exportar_um_xls_com_parametros_invalidos(initial:Initial):
    auth = initial["auth"]
    data = [
        {"col1": "value1", "col2": "value2", "col3": "value3"},
        {"col1": "value1", "col2": "value2", "col3": "value3"},
        {"col1": "value1", "col2": "value2", "col3": "value3"},
    ]
    name = "plantest"
    json = {"data": data, "name": name}
    output = requests.post(EXPORT_XLS_URL, json=json, headers=auth)
    assert output.status_code == 415

def test_nao_deve_exportar_um_xls_com_dados_invalidos(initial:Initial):
    auth = initial["auth"]
    columns = "column"
    data = [
        {"col1": "value1", "col2": "value2", "col3": "value3"},
        {"col1": "value1", "col2": "value2", "col3": "value3"},
        {"col1": "value1", "col2": "value2", "col3": "value3"},
    ]
    name = "plantest"
    json = {"data": data, "name": name, "columns": columns}
    output = requests.post(EXPORT_XLS_URL, json=json, headers=auth)
    assert output.status_code == 400
