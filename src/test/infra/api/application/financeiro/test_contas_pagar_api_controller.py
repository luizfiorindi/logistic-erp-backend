from datetime import datetime
from typing import TypedDict

import pytest
import requests # type:ignore

from src.domain.financeiro.centro_custo.centro_custo import CentroCusto
from src.domain.financeiro.centro_custo.centro_custo_repository_database import CentroCustoRepositoryDataBase
from src.domain.financeiro.contas_bancaria.conta_bancaria import ContaBancaria
from src.domain.financeiro.contas_bancaria.conta_bancaria_repository_database import ContaBancariaRepositoryDataBase
from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository import FiltrosContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository_database import ContasPagarRepositoryDataBase
from src.domain.financeiro.plano_contas.plano_contas import PlanoContas
from src.domain.financeiro.plano_contas.plano_contas_repository_database import PlanoContasRepositoryDataBase
from src.domain.financeiro.status_contas_pagar.status_contas_pagar import StatusContasPagar
from src.domain.financeiro.status_contas_pagar.status_contas_pagar_repository_database import StatusContasPagarRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


Initial = TypedDict("Initial", {
    "auth":dict,
    "auth2":dict,
})

ID_USUARIO = "SISTEMA"

BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"
LANCAR_URL = BASE_URL + "/financeiro/contas_pagar/lancar"
CONSULTAR_VARIOS_URL = BASE_URL + "/financeiro/contas_pagar/consultar_varios"
ALTERAR_URL = BASE_URL + "/financeiro/contas_pagar/alterar"
EXCLUIR_URL = BASE_URL + "/financeiro/contas_pagar/excluir"
CONSULTAR_URL = BASE_URL + "/financeiro/contas_pagar/consultar"
ALTERAR_STATUS_URL = BASE_URL + "/financeiro/contas_pagar/alterar_status"
APROVAR_URL = BASE_URL + "/financeiro/contas_pagar/aprovar"
BAIXAR_URL = BASE_URL + "/financeiro/contas_pagar/baixar"
CANCELAR_BAIXA_URL = BASE_URL + "/financeiro/contas_pagar/cancelar_baixa"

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

@pytest.fixture(scope="module")
def get_ct_pc():
    connection = PyodbcConnection()
    repository_ct = CentroCustoRepositoryDataBase(connection)
    repository_pl = PlanoContasRepositoryDataBase(connection)
    ct = CentroCusto(-1, "teste-contas-pagar", True, ID_USUARIO)
    repository_ct.salvar(ct)
    list_ct = repository_ct.consultar_varios()
    if list_ct is None: return
    ct_id = -1
    pl_id = -1
    for e in list_ct:
        if e.descricao == ct.descricao:
            ct_id = e.id
            new_ct = e
    pl = PlanoContas(-1, ct_id, "teste-contas_pagar", True, ID_USUARIO)
    repository_pl.salvar(pl)
    list_pl = repository_pl.consultar_varios()
    if list_pl is None: return
    for e in list_pl:
        if e.descricao == pl.descricao:
            pl_id = e.id
    yield {"ct_id": ct_id, "pl_id": pl_id}
    repository_pl.excluir(pl_id)
    repository_ct.excluir(new_ct)

@pytest.fixture
def get_conta_bancaria():
    connection = PyodbcConnection()
    repository_cb = ContaBancariaRepositoryDataBase(connection)
    conta_bancaria = ContaBancaria(-1, 1, "teste-contas-pagar", "TCP", True)
    repository_cb.salvar(conta_bancaria)
    output = repository_cb.consultar_varios()
    if output is None: return
    id = -1
    for cb in output:
        if cb.conta == conta_bancaria.conta:
            id = cb.id
    yield id
    repository_cb.excluir(id)

@pytest.fixture
def get_status():
    connection = PyodbcConnection()
    repository_status = StatusContasPagarRepositoryDataBase(connection)
    status_cp = StatusContasPagar(-1, "teste-contas_pagar", True)
    repository_status.salvar(status_cp, ID_USUARIO)
    output = repository_status.consultar(-1, status_cp.descricao)
    if output is None: return
    id = output.id
    yield id
    repository_status.excluir(id)

def excluir(doc:str):
    connection = PyodbcConnection()
    repository = ContasPagarRepositoryDataBase(connection)
    filtros = FiltrosContasPagar({
        "centro_custo": -1,
        "plano_contas": -1,
        "documento": doc,
        "data_ini_vencimento": datetime(2024, 5, 1),
        "data_fim_vencimento": datetime(2024, 5, 30),
        "id_cliente": -1,
        "id_colaborador": -1,
    })
    output = repository.consultar_varios(filtros)
    if output is None:
        return
    for e in output:
        if e.documento == filtros["documento"]:
            repository.excluir(e.id)

class TestLancar:
    def test_deve_lancar_uma_contas_pagar(self, initial:Initial, get_ct_pc):
        auth = initial["auth"]
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=250.5, 
                                   documento="DOC-API-001", 
                                   data_vencimento=datetime(2024, 5, 8),
                                   id_centro_custo=get_ct_pc["ct_id"], 
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        json = contas_pagar.toJson()
        output = requests.post(LANCAR_URL, json=json, headers=auth)
        excluir(contas_pagar.documento)
        assert output.status_code == 200

    def test_nao_deve_lancar_uma_contas_pagar_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(LANCAR_URL, json={}, headers=auth)
        assert output.status_code == 415
    
    def test_nao_deve_lancar_uma_contas_pagar_com_parametros_invalidos(self, initial:Initial):
        auth = initial["auth"]
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="", 
                                   valor=250.5, 
                                   documento="DOC-API-001", 
                                   data_vencimento=datetime(2024, 5, 8),
                                   id_centro_custo=-1, 
                                   id_plano_contas=-1
                                  )
        json = contas_pagar.toJson()
        output = requests.post(LANCAR_URL, json=json, headers=auth)
        assert output.status_code == 400

    def test_nao_deve_lancar_uma_contas_pagar_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        output = requests.post(LANCAR_URL, json={}, headers=auth2)
        assert output.status_code == 403

class TestConsultarVarios:
    def test_deve_consultar_varias_contas_pagar(self, initial:Initial, get_ct_pc):
        auth = initial["auth"]
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=250.5, 
                                   documento="DOC-API-002", 
                                   data_vencimento=datetime(2024, 5, 8),
                                   id_centro_custo=get_ct_pc["ct_id"], 
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        json = contas_pagar.toJson()
        requests.post(LANCAR_URL, json=json, headers=auth)
        requests.post(LANCAR_URL, json=json, headers=auth)
        json2 = {
            "centro_custo": -1,
            "plano_contas": -1,
            "documento": json["documento"],
            "data_ini_vencimento": "2024-05-01T00:00:00",
            "data_fim_vencimento": "2024-05-30T00:23:59"
        }
        output = requests.post(CONSULTAR_VARIOS_URL, json=json2, headers=auth)
        excluir(contas_pagar.documento)
        json_data = output.json()
        contas_pagar_list = json_data["contas_pagar_list"]
        assert output.status_code == 200
        assert len(contas_pagar_list) >= 2
    
    def test_nao_deve_consultar_varias_contas_pagar_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        json = {
            "centro_custo": -1,
            "plano_contas": -1,
            "documento": "DOC-INVALIDO-API"
        }
        output = requests.post(CONSULTAR_VARIOS_URL, json=json, headers=auth)
        assert output.status_code == 415
    
    def test_nao_deve_consultar_varias_contas_pagar_com_parametros_invalidos(self, initial:Initial):
        auth = initial["auth"]
        json = {
            "centro_custo": -1,
            "plano_contas": -1,
            "documento": "DOC-INVALIDO-API",
            "data_ini_vencimento": "",
            "data_fim_vencimento": ""
        }
        output = requests.post(CONSULTAR_VARIOS_URL, json=json, headers=auth)
        assert output.status_code == 415
    
    def test_nao_deve_consultar_varias_contas_pagar_nao_cadastradas(self, initial:Initial):
        auth = initial["auth"]
        json = {
            "centro_custo": -1,
            "plano_contas": -1,
            "documento": "DOC-INVALIDO-API",
            "data_ini_vencimento": "2024-05-01T00:00:00",
            "data_fim_vencimento": "2024-05-30T00:23:59"
        }
        output = requests.post(CONSULTAR_VARIOS_URL, json=json, headers=auth)
        assert output.status_code == 404
    
    def test_nao_deve_consultar_varias_contas_pagar_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        json = {
            "centro_custo": -1,
            "plano_contas": -1,
            "documento": "DOC-INVALIDO-API",
            "data_ini_vencimento": "2024-05-01T00:00:00",
            "data_fim_vencimento": "2024-05-30T00:23:59"
        }
        output = requests.post(CONSULTAR_VARIOS_URL, json=json, headers=auth2)
        assert output.status_code == 403
    
class TestAlterar:
    def test_deve_alterar_uma_contas_pagar(self, initial:Initial, get_ct_pc):
        auth = initial["auth"]
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=250.5, 
                                   documento="DOC-API-003", 
                                   data_vencimento=datetime(2024, 5, 8),
                                   id_centro_custo=get_ct_pc["ct_id"], 
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        json = contas_pagar.toJson()
        requests.post(LANCAR_URL, json=json, headers=auth)
        json2 = {
            "centro_custo": -1,
            "plano_contas": -1,
            "documento": json["documento"],
            "data_ini_vencimento": "2024-05-01T00:00:00",
            "data_fim_vencimento": "2024-05-30T00:23:59"
        }
        output = requests.post(CONSULTAR_VARIOS_URL, json=json2, headers=auth)
        if output.status_code != 200:
            assert False
        json_list = output.json()
        cp_new = json_list["contas_pagar_list"][0]
        cp_new["documento"] = "DOC-API-ALTERADA"
        output2 = requests.post(ALTERAR_URL, json=cp_new, headers=auth)
        json2["documento"] = cp_new["documento"]
        output3 = requests.post(CONSULTAR_VARIOS_URL, json=json2, headers=auth)
        excluir(cp_new["documento"])
        assert output2.status_code == 200
        assert output3.status_code == 200

    def test_nao_deve_alterar_uma_contas_pagar_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(ALTERAR_URL, json={}, headers=auth)
        assert output.status_code == 415

    def test_nao_deve_alterar_uma_contas_pagar_nao_cadastrada(self, initial:Initial):
        auth = initial["auth"]
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=250.5, 
                                   documento="DOC-API-003", 
                                   data_vencimento=datetime(2024, 5, 8),
                                   id_centro_custo=-1, 
                                   id_plano_contas=-1
                                  )
        json = contas_pagar.toJson()
        output = requests.post(ALTERAR_URL, json=json, headers=auth)
        assert output.status_code == 400
    
    def test_nao_deve_alterar_uma_contas_pagar_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        output = requests.post(ALTERAR_URL, json={}, headers=auth2)
        assert output.status_code == 403

class TestExcluir:
    def test_deve_excluir_uma_contas_pagar(self, initial:Initial, get_ct_pc):
        auth = initial["auth"]
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=250.5, 
                                   documento="DOC-API-003", 
                                   data_vencimento=datetime(2024, 5, 8),
                                   id_centro_custo=get_ct_pc["ct_id"], 
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        json = contas_pagar.toJson()
        requests.post(LANCAR_URL, json=json, headers=auth)
        json2 = {
            "centro_custo": -1,
            "plano_contas": -1,
            "documento": json["documento"],
            "data_ini_vencimento": "2024-05-01T00:00:00",
            "data_fim_vencimento": "2024-05-30T00:23:59"
        }
        output = requests.post(CONSULTAR_VARIOS_URL, json=json2, headers=auth)
        if output.status_code != 200:
            assert False        
        json_list = output.json()
        cp = json_list["contas_pagar_list"][0]
        output2 = requests.post(EXCLUIR_URL, json={"id": cp["id"]}, headers=auth)
        assert output2.status_code == 200

    def test_nao_deve_excluir_uma_contas_pagar_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(EXCLUIR_URL, json={}, headers=auth)
        assert output.status_code == 415

    def test_nao_deve_excluir_uma_contas_pagar_nao_cadastrada(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(EXCLUIR_URL, json={"id": -1}, headers=auth)
        assert output.status_code == 400
    
    def test_nao_deve_excluir_uma_contas_pagar_com_usuario_sem_acesso(self, initial:Initial):
        auth2 = initial["auth2"]
        output = requests.post(EXCLUIR_URL, json={"id": -1}, headers=auth2)
        assert output.status_code == 403

class TestConsultar:
    def test_deve_consultar_uma_contas_pagar(self, initial:Initial, get_ct_pc):
        auth = initial["auth"]
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=250.5, 
                                   documento="DOC-API-005", 
                                   data_vencimento=datetime(2024, 5, 8),
                                   id_centro_custo=get_ct_pc["ct_id"], 
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        json = contas_pagar.toJson()
        requests.post(LANCAR_URL, json=json, headers=auth)
        json2 = {
            "centro_custo": -1,
            "plano_contas": -1,
            "documento": json["documento"],
            "data_ini_vencimento": "2024-05-01T00:00:00",
            "data_fim_vencimento": "2024-05-30T00:23:59"
        }
        output = requests.post(CONSULTAR_VARIOS_URL, json=json2, headers=auth)
        if output.status_code != 200:
            assert False
        json_list = output.json()
        cp = json_list["contas_pagar_list"][0]
        output2 = requests.post(CONSULTAR_URL, json={"id": cp["id"]}, headers=auth)
        excluir(cp["documento"])
        json_cp = output2.json()
        assert output2.status_code == 200
        assert json_cp["id"] == cp["id"]

    def test_nao_deve_consultar_uma_contas_pagar_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(CONSULTAR_URL, json={}, headers=auth)
        assert output.status_code == 415
    
    def test_nao_deve_consultar_uma_contas_pagar_nao_cadastrada(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(CONSULTAR_URL, json={"id": -1}, headers=auth)
        assert output.status_code == 404

    def test_nao_deve_consultar_uma_contas_pagar_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        output = requests.post(CONSULTAR_URL, json={}, headers=auth2)
        assert output.status_code == 403

class TestAlterarStatus:
    def test_deve_alterar_o_status_de_uma_contas_pagar(self, initial:Initial, get_ct_pc, get_status):
        auth = initial["auth"]
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=250.5, 
                                   documento="DOC-API-005", 
                                   data_vencimento=datetime(2024, 5, 8),
                                   id_centro_custo=get_ct_pc["ct_id"], 
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        json = contas_pagar.toJson()
        requests.post(LANCAR_URL, json=json, headers=auth)
        json2 = {
            "centro_custo": -1,
            "plano_contas": -1,
            "documento": json["documento"],
            "data_ini_vencimento": "2024-05-01T00:00:00",
            "data_fim_vencimento": "2024-05-30T00:23:59"
        }
        output = requests.post(CONSULTAR_VARIOS_URL, json=json2, headers=auth)
        if output.status_code != 200:
            assert False
        json_list = output.json()
        cp = json_list["contas_pagar_list"][0]
        json_data = {"id": cp["id"], "id_status": get_status}
        output2 = requests.post(ALTERAR_STATUS_URL, json=json_data, headers=auth)
        output3 = requests.post(CONSULTAR_URL, json={"id": cp["id"]}, headers=auth)
        excluir(cp["documento"])
        json_cp = output3.json()
        assert output2.status_code == 200
        assert json_cp["id_status"] == get_status

    def test_nao_deve_alterar_o_status_de_uma_contas_pagar_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(ALTERAR_STATUS_URL, json={}, headers=auth)
        assert output.status_code == 415
    
    def test_nao_deve_alterar_o_status_de_uma_contas_pagar_nao_cadastrada(self, initial:Initial):
        auth = initial["auth"]
        json_data = {"id": -1, "id_status": -1}
        output = requests.post(ALTERAR_STATUS_URL, json=json_data, headers=auth)
        assert output.status_code == 400

    def test_nao_deve_alterar_o_status_de_uma_contas_pagar_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        json_data = {"id": -1, "id_status": -1}
        output = requests.post(ALTERAR_STATUS_URL, json=json_data, headers=auth2)
        assert output.status_code == 403

class TestAprovar:
    def test_deve_aprovar_uma_contas_pagar(self, initial:Initial, get_ct_pc):
        auth = initial["auth"]
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=250.5, 
                                   documento="DOC-API-005", 
                                   data_vencimento=datetime(2024, 5, 8),
                                   id_centro_custo=get_ct_pc["ct_id"], 
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        json = contas_pagar.toJson()
        requests.post(LANCAR_URL, json=json, headers=auth)
        json2 = {
            "centro_custo": -1,
            "plano_contas": -1,
            "documento": json["documento"],
            "data_ini_vencimento": "2024-05-01T00:00:00",
            "data_fim_vencimento": "2024-05-30T00:23:59"
        }
        output = requests.post(CONSULTAR_VARIOS_URL, json=json2, headers=auth)
        if output.status_code != 200:
            assert False
        json_list = output.json()
        cp = json_list["contas_pagar_list"][0]
        json_data = {"id": cp["id"], "aprovado": True}
        output2 = requests.post(APROVAR_URL, json=json_data, headers=auth)
        output3 = requests.post(CONSULTAR_URL, json={"id": cp["id"]}, headers=auth)
        cp_json = output3.json()
        excluir(cp["documento"])
        assert output2.status_code == 200
        assert cp_json["aprovado"] is True

    def test_nao_deve_aprovar_uma_contas_pagar_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(APROVAR_URL, json={}, headers=auth)
        assert output.status_code == 415
    
    def test_nao_deve_aprovar_uma_contas_pagar_nao_cadastrada(self, initial:Initial):
        auth = initial["auth"]
        json_data = {"id": -1, "aprovado": False}
        output = requests.post(APROVAR_URL, json=json_data, headers=auth)
        assert output.status_code == 400
    
    def test_nao_deve_aprovar_uma_contas_pagar_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        json_data = {"id": -1, "aprovado": False}
        output = requests.post(APROVAR_URL, json=json_data, headers=auth2)
        assert output.status_code == 403
    
class TestBaixar:
    def test_deve_baixar_uma_contas_pagar(self, initial:Initial, get_ct_pc, get_conta_bancaria):
        auth = initial["auth"]
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=250.5, 
                                   documento="DOC-API-006", 
                                   data_vencimento=datetime(2024, 5, 8),
                                   id_centro_custo=get_ct_pc["ct_id"], 
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        json = contas_pagar.toJson()
        requests.post(LANCAR_URL, json=json, headers=auth)
        json2 = {
            "centro_custo": -1,
            "plano_contas": -1,
            "documento": json["documento"],
            "data_ini_vencimento": "2024-05-01T00:00:00",
            "data_fim_vencimento": "2024-05-30T00:23:59"
        }
        output = requests.post(CONSULTAR_VARIOS_URL, json=json2, headers=auth)
        if output.status_code != 200:
            assert False
        json_list = output.json()
        cp = json_list["contas_pagar_list"][0]
        json_data = {"id": cp["id"], "aprovado": True}
        requests.post(APROVAR_URL, json=json_data, headers=auth)
        json_data2 = {
            "id": cp["id"],
            "id_conta_bancaria": get_conta_bancaria,
            "data_pagamento": "2024-05-08T00:00:00",
            "valor_pago":250.5,
        }
        output2 = requests.post(BAIXAR_URL, json=json_data2, headers=auth)
        output3 = requests.post(CONSULTAR_URL, json={"id": cp["id"]}, headers=auth)
        excluir(cp["documento"])
        cp_baixada = output3.json()
        assert output2.status_code == 200
        assert cp_baixada["id_conta_bancaria"] == get_conta_bancaria
        assert cp_baixada["data_pagamento"] == json_data2["data_pagamento"]
        assert cp_baixada["valor_pagamento"] == json_data2["valor_pago"]

    def test_nao_deve_baixar_uma_contas_pagar_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(BAIXAR_URL, json={}, headers=auth)
        assert output.status_code == 415

    def test_nao_deve_baixar_uma_contas_pagar_nao_cadastrada(self, initial:Initial):
        auth = initial["auth"]
        json_data = {
            "id": -1,
            "id_conta_bancaria": -1,
            "data_pagamento": "2024-05-08T00:00:00",
            "valor_pago":250.5,
        }
        output = requests.post(BAIXAR_URL, json=json_data, headers=auth)
        assert output.status_code == 400
    
    def test_nao_deve_baixar_uma_contas_pagar_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        output = requests.post(BAIXAR_URL, json={}, headers=auth2)
        assert output.status_code == 403

class TestCancelarBaixa:
    def test_deve_cancelar_uma_baixa_de_uma_contas_pagar(self, initial:Initial, get_ct_pc, get_conta_bancaria):
        auth = initial["auth"]
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=250.5, 
                                   documento="DOC-API-007", 
                                   data_vencimento=datetime(2024, 5, 8),
                                   id_centro_custo=get_ct_pc["ct_id"], 
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        json = contas_pagar.toJson()
        requests.post(LANCAR_URL, json=json, headers=auth)
        json2 = {
            "centro_custo": -1,
            "plano_contas": -1,
            "documento": json["documento"],
            "data_ini_vencimento": "2024-05-01T00:00:00",
            "data_fim_vencimento": "2024-05-30T00:23:59"
        }
        output = requests.post(CONSULTAR_VARIOS_URL, json=json2, headers=auth)
        if output.status_code != 200:
            assert False
        json_list = output.json()
        cp = json_list["contas_pagar_list"][0]
        json_data = {"id": cp["id"], "aprovado": True}
        requests.post(APROVAR_URL, json=json_data, headers=auth)
        json_data2 = {
            "id": cp["id"],
            "id_conta_bancaria": get_conta_bancaria,
            "data_pagamento": "2024-05-08T00:00:00",
            "valor_pago":250.5,
        }
        requests.post(BAIXAR_URL, json=json_data2, headers=auth)
        output2 = requests.post(CANCELAR_BAIXA_URL, json={"id": cp["id"]}, headers=auth)
        output3 = requests.post(CONSULTAR_URL, json={"id": cp["id"]}, headers=auth)
        excluir(cp["documento"])
        cp_cancelada = output3.json()
        assert output2.status_code == 200
        assert cp_cancelada["id_conta_bancaria"] is None
        assert cp_cancelada["data_pagamento"] is None
        assert cp_cancelada["valor_pagamento"] is None

    def test_nao_deve_cancelar_uma_baixa_de_uma_contas_pagar_com_parametros_incorretos(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(CANCELAR_BAIXA_URL, json={}, headers=auth)
        assert output.status_code == 415

    def test_nao_deve_cancelar_uma_baixa_de_uma_contas_pagar_nao_cadastrada(self, initial:Initial):
        auth = initial["auth"]
        output = requests.post(CANCELAR_BAIXA_URL, json={"id": -1}, headers=auth)
        assert output.status_code == 400
    
    def test_nao_deve_cancelar_uma_baixa_de_uma_contas_pagar_com_usuario_sem_permissao(self, initial:Initial):
        auth2 = initial["auth2"]
        output = requests.post(CANCELAR_BAIXA_URL, json={}, headers=auth2)
        assert output.status_code == 403
