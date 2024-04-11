import pytest
import requests # type:ignore
from typing import TypedDict

from src.domain.gente_e_gestao.colaborador.colaborador import Colaborador
from src.domain.gente_e_gestao.colaborador.colaborador_repository_database import ColaboradorRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


Initial = TypedDict("Initial", {
    "auth":dict,
    "auth2":dict,
})

BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"
SALVAR_URL = BASE_URL + "/gente_e_gestao/colaborador/salvar"
CONSULTAR_URL = BASE_URL + "/gente_e_gestao/colaborador/consultar"
ALTERAR_URL = BASE_URL + "/gente_e_gestao/colaborador/alterar"
EXCLUIR_URL = BASE_URL + "/gente_e_gestao/colaborador/excluir"
CONSULTAR_VARIOS_URL = BASE_URL + "/gente_e_gestao/colaborador/consultar_varios"

@pytest.fixture(scope="module")
def initial() -> Initial:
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
    return Initial({
        "auth": {},
        "auth2": {},
    })

@pytest.fixture
def get_colaboradores():
    colaborador1 = Colaborador(nome="colaborador1", cpf="47613876020")
    colaborador2 = Colaborador(nome="colaborador2", cpf="56091076019")
    json1 = colaborador1.toJson()
    json2 = colaborador2.toJson()
    return [
        json1,
        json2,
    ]

def excluir(cpf:str) -> None:
    connection = PyodbcConnection()
    repository = ColaboradorRepositoryDataBase(connection)
    colaboradores = repository.consultar_varios(cpf=cpf)
    if colaboradores is None:
        return
    for col in colaboradores:
        repository.excluir(col.id)

class TestSalvar:
    def test_deve_salvar_um_colaborador(self, initial:Initial, get_colaboradores):
        auth = initial["auth"]
        data = get_colaboradores[0]
        output = requests.post(SALVAR_URL, json=data, headers=auth)
        excluir(data["cpf"])
        assert output.status_code == 200
    
    def test_nao_deve_salvar_um_colaborador_com_parametros_incorretos(self, initial:Initial, get_colaboradores):
        auth = initial["auth"]
        data = get_colaboradores[0]
        data["data_ini_ferias"] = "9393839839"
        output = requests.post(SALVAR_URL, json=data, headers=auth)
        assert output.status_code == 415
    
    def test_nao_deve_salvar_um_colaborador_ja_cadastrado(self, initial:Initial, get_colaboradores):
        auth = initial["auth"]
        data = get_colaboradores[0]
        requests.post(SALVAR_URL, json=data, headers=auth)
        outout = requests.post(SALVAR_URL, json=data, headers=auth)
        excluir(cpf=data["cpf"])
        assert outout.status_code == 400

    def test_nao_deve_salvar_um_colaborador_com_usuario_sem_permissao(self, initial:Initial, get_colaboradores):
        auth2 = initial["auth2"]
        data = get_colaboradores[0]
        output = requests.post(SALVAR_URL, json=data, headers=auth2)
        assert output.status_code == 403

class TestConsultarVarios:
    def test_deve_consultar_varios_colaboradores(self, initial:Initial, get_colaboradores):
        auth = initial["auth"]
        data1 = get_colaboradores[0]
        data2 = get_colaboradores[1]
        requests.post(SALVAR_URL, json=data1, headers=auth)
        requests.post(SALVAR_URL, json=data2, headers=auth)
        output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth)
        excluir(cpf=data1["cpf"])
        excluir(cpf=data2["cpf"])
        json_list = output.json()
        assert output.status_code == 200
        assert len(json_list["colaboradores"]) >= 2
    
    def test_deve_consultar_varios_colaboradores_por_cpf_e_nome(self, initial:Initial, get_colaboradores):
        auth = initial["auth"]
        data1 = get_colaboradores[0]
        data2 = get_colaboradores[1]
        requests.post(SALVAR_URL, json=data1, headers=auth)
        requests.post(SALVAR_URL, json=data2, headers=auth) 
        output = requests.post(CONSULTAR_VARIOS_URL, json={"cpf": data1["cpf"]}, headers=auth)
        output2 = requests.post(CONSULTAR_VARIOS_URL, json={"nome": data2["nome"]}, headers=auth)
        excluir(cpf=data1["cpf"])
        excluir(cpf=data2["cpf"])
        json_list = output.json()
        json_list2 = output2.json()
        assert output.status_code == 200
        assert output2.status_code == 200
        assert len(json_list["colaboradores"]) == 1
        assert len(json_list2["colaboradores"]) == 1

    def test_nao_deve_consultar_varios_colaboradores_nao_cadastrado(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(CONSULTAR_VARIOS_URL, json={"cpf": "00000000000"}, headers=auth)
        assert output.status_code == 404
    
    def test_nao_deve_consultar_varios_colaboradores_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        output = requests.post(CONSULTAR_VARIOS_URL, json={}, headers=auth2)
        assert output.status_code == 403

class TestAlterar:
    def test_deve_alterar_um_colaborador(self, initial:Initial, get_colaboradores):
        auth = initial["auth"]
        data = get_colaboradores[1]
        requests.post(SALVAR_URL, json=data, headers=auth)
        output = requests.post(CONSULTAR_VARIOS_URL, json={"cpf": data["cpf"]}, headers=auth)
        if output.status_code != 200:
            assert False
        json = output.json()
        alter_colaborador = json["colaboradores"][0]
        alter_colaborador["data_ini_ferias"] = "2024-04-11"
        alter_colaborador["data_fim_ferias"] = "2024-04-21"
        output2 = requests.post(ALTERAR_URL, json=alter_colaborador, headers=auth)
        output3 = requests.post(CONSULTAR_VARIOS_URL, json={"cpf": data["cpf"]}, headers=auth)
        excluir(cpf=alter_colaborador["cpf"])
        json2 = output3.json()
        new_colaborador = json2["colaboradores"][0]
        assert output2.status_code == 200
        assert output3.status_code == 200
        assert new_colaborador["id"] == alter_colaborador["id"]
        assert new_colaborador["data_ini_ferias"] == alter_colaborador["data_ini_ferias"]
        assert new_colaborador["data_fim_ferias"] == alter_colaborador["data_fim_ferias"]

    def test_nao_deve_alterar_um_colaborador_com_parametros_incorretos(self, initial:Initial, get_colaboradores):
        auth = initial["auth"]
        data = get_colaboradores[1]
        data["data_ini_ferias"] = "49820498r"
        output = requests.post(ALTERAR_URL, json=data, headers=auth)
        assert output.status_code == 415

    def test_nao_deve_alterar_um_colaborador_nao_cadastrado(self, initial:Initial, get_colaboradores):
        auth = initial["auth"]
        data = get_colaboradores[1]
        output = requests.post(ALTERAR_URL, json=data, headers=auth)
        assert output.status_code == 400

    def test_nao_deve_alterar_um_colaborador_com_usuario_sem_permissao(self, initial:Initial, get_colaboradores):
        auth2 = initial["auth2"]
        data = get_colaboradores[1]
        output = requests.post(ALTERAR_URL, json=data, headers=auth2)
        assert output.status_code == 403

class TestConsultar:
    def test_deve_consultar_um_colaborador(self, initial:Initial, get_colaboradores):
        auth = initial["auth"]
        data = get_colaboradores[0]
        requests.post(SALVAR_URL, json=data, headers=auth)
        output = requests.post(CONSULTAR_VARIOS_URL, json={"cpf": data["cpf"]}, headers=auth)
        if output.status_code != 200:
            assert False
        json_list = output.json()
        json = json_list["colaboradores"][0]
        output2 = requests.post(CONSULTAR_URL, json={"id": json["id"]}, headers=auth)
        json2 = output2.json()
        excluir(cpf=json["cpf"])
        assert output2.status_code == 200
        assert json2["id"] == json["id"]
        assert json2["nome"] == json["nome"]

    def test_nao_deve_consultar_um_colaborador_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(CONSULTAR_URL, json={}, headers=auth)
        assert output.status_code == 415
    
    def test_nao_deve_consultar_um_colaborador_nao_cadastrado(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(CONSULTAR_URL, json={"id": -1}, headers=auth)
        assert output.status_code == 404
    
    def test_nao_deve_consultar_um_colaborador_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        output = requests.post(CONSULTAR_URL, json={"id": -1}, headers=auth2)
        assert output.status_code == 403
