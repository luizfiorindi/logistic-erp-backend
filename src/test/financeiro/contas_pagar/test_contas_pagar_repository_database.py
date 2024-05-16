from datetime import datetime
import pytest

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


ID_USUARIO = "SISTEMA"

@pytest.fixture(scope="module")
def connection():
    connection = PyodbcConnection()
    try:
        connection.execute("select 1", [])
    except:
        pytest.skip("Depende de rede e banco de dados", allow_module_level=True)
    return connection

@pytest.fixture(scope="module")
def get_ct_pc(connection):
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
def get_conta_bancaria(connection):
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
def get_status(connection):
    repository_status = StatusContasPagarRepositoryDataBase(connection)
    status_cp = StatusContasPagar(-1, "teste-contas_pagar", True)
    repository_status.salvar(status_cp, ID_USUARIO)
    output = repository_status.consultar(-1, status_cp.descricao)
    if output is None: return
    id = output.id
    yield id
    repository_status.excluir(id)


class TestLancar:
    def test_deve_lancar_uma_contas_pagar(self, connection, get_ct_pc):
        repository = ContasPagarRepositoryDataBase(connection)
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=150.5, 
                                   data_vencimento=datetime(2024, 5, 10), 
                                   documento="DOC-TESTE-001",
                                   id_centro_custo=get_ct_pc["ct_id"],
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        output = repository.lancar(contas_pagar, ID_USUARIO)
        filtros = FiltrosContasPagar({
            "data_ini_vencimento": datetime(2024, 5, 10),
            "data_fim_vencimento": datetime(2024, 5, 10),
            "centro_custo": contas_pagar.id_centro_custo,
            "plano_contas": contas_pagar.id_plano_contas,
            "documento": contas_pagar.documento,
            "id_cliente": -1,
            "id_colaborador": -1,
        })
        output2 = repository.consultar_varios(filtros)
        if output2 is None:
            assert False
        repository.excluir(output2[0].id)
        assert output is True
        assert output2[0].descricao == contas_pagar.descricao
        assert output2[0].valor == contas_pagar.valor
        assert output2[0].data_vencimento == contas_pagar.data_vencimento
        assert output2[0].documento == contas_pagar.documento
        assert output2[0].id_centro_custo == contas_pagar.id_centro_custo
        assert output2[0].id_plano_contas == contas_pagar.id_plano_contas

class TestConsultarVarios:
    def test_deve_consultar_varios_contas_pagar(self, connection, get_ct_pc):
        repository = ContasPagarRepositoryDataBase(connection)
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=150.5, 
                                   data_vencimento=datetime(2024, 5, 10), 
                                   documento="DOC-TESTE-002",
                                   id_centro_custo=get_ct_pc["ct_id"],
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        repository.lancar(contas_pagar, ID_USUARIO)
        repository.lancar(contas_pagar, ID_USUARIO)
        filtros = FiltrosContasPagar({
            "data_ini_vencimento": datetime(2024, 5, 10),
            "data_fim_vencimento": datetime(2024, 5, 10),
            "documento": contas_pagar.documento,
            "centro_custo": contas_pagar.id_centro_custo,
            "plano_contas": contas_pagar.id_plano_contas,
            "id_cliente": -1,
            "id_colaborador": -1,
        })
        output = repository.consultar_varios(filtros)
        assert output is not None
        repository.excluir(output[0].id)
        repository.excluir(output[1].id)
        assert len(output) == 2
        assert output[0].descricao == contas_pagar.descricao
        assert output[0].valor == contas_pagar.valor
        assert output[0].data_vencimento == contas_pagar.data_vencimento
        assert output[0].documento == contas_pagar.documento
        assert output[0].id_centro_custo == contas_pagar.id_centro_custo
        assert output[0].id_plano_contas == contas_pagar.id_plano_contas
        assert output[0].aprovado == contas_pagar.aprovado
        assert output[0].dados_pagamento == contas_pagar.dados_pagamento
        assert output[0].data_aprovado == contas_pagar.data_aprovado
        assert output[0].data_pagamento == contas_pagar.data_pagamento
        assert output[0].id_cliente == contas_pagar.id_cliente
        assert output[0].id_colaborador == contas_pagar.id_colaborador
        assert output[0].id_conta_bancaria == contas_pagar.id_conta_bancaria
        assert output[0].id_status == contas_pagar.id_status
        assert output[0].id_filial == contas_pagar.id_filial
        assert output[0].id_guia_fiscal == contas_pagar.id_guia_fiscal
        assert output[0].obs == contas_pagar.obs
        assert output[0].parcela == contas_pagar.parcela
        assert output[0].descricao_parcela == contas_pagar.descricao_parcela
        assert output[0].id_faturamento_coligada == contas_pagar.id_faturamento_coligada
        assert output[0].usuario_cadastro == ID_USUARIO
        assert output[0].valor_pagamento == contas_pagar.valor_pagamento
        assert output[0].usuario_aprovado == contas_pagar.usuario_aprovado
        assert output[0].usuario_baixa == contas_pagar.usuario_baixa
        assert output[0].desc_centro_custo == "teste-contas-pagar"
        assert output[0].desc_plano_contas == "TESTE-CONTAS_PAGAR"
        assert output[0].desc_cliente is None
        assert output[0].desc_colaborador is None
        assert output[0].desc_conta_bancaria is None
        assert output[0].desc_status is None
        assert output[0].desc_filial is None
    
    def test_nao_deve_consultar_varios_contas_pagar_nao_cadastrado(self, connection):
        repository = ContasPagarRepositoryDataBase(connection)
        filtros = FiltrosContasPagar({
            "data_ini_vencimento": datetime(2024, 5, 10),
            "data_fim_vencimento": datetime(2024, 5, 10),
            "documento": "DOC-INVALIDO",
            "centro_custo": -1,
            "plano_contas": -1,
            "id_cliente": -1,
            "id_colaborador": -1,
        })
        output = repository.consultar_varios(filtros)
        assert output is None

class TestExcluir:
    def test_deve_excluir_uma_contas_pagar(self, connection, get_ct_pc):
        repository = ContasPagarRepositoryDataBase(connection)
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=150.5, 
                                   data_vencimento=datetime(2024, 5, 10), 
                                   documento="DOC-TESTE-003",
                                   id_centro_custo=get_ct_pc["ct_id"],
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        repository.lancar(contas_pagar, ID_USUARIO)
        filtros = FiltrosContasPagar({
            "data_ini_vencimento": datetime(2024, 5, 10),
            "data_fim_vencimento": datetime(2024, 5, 10),
            "documento": contas_pagar.documento,
            "centro_custo": contas_pagar.id_centro_custo,
            "plano_contas": contas_pagar.id_plano_contas,
            "id_cliente": -1,
            "id_colaborador": -1,
        })
        output = repository.consultar_varios(filtros)
        if output is None:
            assert False
        output2 = repository.excluir(output[0].id)
        output3 = repository.consultar_varios(filtros)
        assert output2 is True
        assert output3 is None

class TestAlterar:
    def test_deve_alterar_uma_contas_pagar(self, connection, get_ct_pc):
        repository = ContasPagarRepositoryDataBase(connection)
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=150.5, 
                                   data_vencimento=datetime(2024, 5, 10), 
                                   documento="DOC-TESTE-004",
                                   id_centro_custo=get_ct_pc["ct_id"],
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        repository.lancar(contas_pagar, ID_USUARIO)
        filtros = FiltrosContasPagar({
            "data_ini_vencimento": datetime(2024, 5, 10),
            "data_fim_vencimento": datetime(2024, 5, 10),
            "documento": contas_pagar.documento,
            "centro_custo": contas_pagar.id_centro_custo,
            "plano_contas": contas_pagar.id_plano_contas,
            "id_cliente": -1,
            "id_colaborador": -1,
        })
        output = repository.consultar_varios(filtros)
        if output is None:
            assert False
        conta_alterada = ContasPagar(id=output[0].id, 
                                     descricao="alterada",
                                     valor=200, 
                                     data_vencimento=datetime(2024, 5, 12), 
                                     documento="DOC-TESTE-005", 
                                     id_centro_custo=get_ct_pc["ct_id"], 
                                     id_plano_contas=get_ct_pc["pl_id"]
                                     )
        filtros2 = FiltrosContasPagar({
            "data_ini_vencimento": datetime(2024, 5, 12),
            "data_fim_vencimento": datetime(2024, 5, 12),
            "documento": conta_alterada.documento,
            "centro_custo": conta_alterada.id_centro_custo,
            "plano_contas": conta_alterada.id_plano_contas,
            "id_cliente": -1,
            "id_colaborador": -1,
        })
        output2 = repository.alterar(conta_alterada, ID_USUARIO)
        output3 = repository.consultar_varios(filtros2)
        if output3 is None:
            assert False
        new_conta = output3[0]
        repository.excluir(conta_alterada.id)
        assert output2 is True
        assert conta_alterada.id == new_conta.id
        assert conta_alterada.descricao == new_conta.descricao
        assert conta_alterada.valor == new_conta.valor
        assert conta_alterada.data_vencimento == new_conta.data_vencimento

class TestConsultar:
    def test_deve_consultar_uma_contas_pagar(self, connection, get_ct_pc):
        repository = ContasPagarRepositoryDataBase(connection)
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=150.5, 
                                   data_vencimento=datetime(2024, 5, 10), 
                                   documento="DOC-TESTE-006",
                                   id_centro_custo=get_ct_pc["ct_id"],
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        repository.lancar(contas_pagar, ID_USUARIO)
        filtros = FiltrosContasPagar({
            "data_ini_vencimento": datetime(2024, 5, 10),
            "data_fim_vencimento": datetime(2024, 5, 10),
            "documento": contas_pagar.documento,
            "centro_custo": contas_pagar.id_centro_custo,
            "plano_contas": contas_pagar.id_plano_contas,
            "id_cliente": -1,
            "id_colaborador": -1,
        })
        output = repository.consultar_varios(filtros)
        if output is None:
            assert False
        new_conta = output[0]
        output2 = repository.consultar(new_conta.id)
        repository.excluir(new_conta.id)
        assert output2 is not None
        assert output2.descricao == contas_pagar.descricao
        assert output2.valor == contas_pagar.valor
        assert output2.data_vencimento == contas_pagar.data_vencimento
        assert output2.documento == contas_pagar.documento
        assert output2.id_centro_custo == contas_pagar.id_centro_custo
        assert output2.id_plano_contas == contas_pagar.id_plano_contas
        assert output2.aprovado == contas_pagar.aprovado
        assert output2.dados_pagamento == contas_pagar.dados_pagamento
        assert output2.data_aprovado == contas_pagar.data_aprovado
        assert output2.data_pagamento == contas_pagar.data_pagamento
        assert output2.id_cliente == contas_pagar.id_cliente
        assert output2.id_colaborador == contas_pagar.id_colaborador
        assert output2.id_conta_bancaria == contas_pagar.id_conta_bancaria
        assert output2.id_status == contas_pagar.id_status
        assert output2.id_filial == contas_pagar.id_filial
        assert output2.id_guia_fiscal == contas_pagar.id_guia_fiscal
        assert output2.obs == contas_pagar.obs
        assert output2.parcela == contas_pagar.parcela
        assert output2.descricao_parcela == contas_pagar.descricao_parcela
        assert output2.id_faturamento_coligada == contas_pagar.id_faturamento_coligada
        assert output2.usuario_cadastro == ID_USUARIO
        assert output2.valor_pagamento == contas_pagar.valor_pagamento
        assert output2.usuario_aprovado == contas_pagar.usuario_aprovado
        assert output2.usuario_baixa == contas_pagar.usuario_baixa
        assert output2.desc_centro_custo == "teste-contas-pagar"
        assert output2.desc_plano_contas == "TESTE-CONTAS_PAGAR"
        assert output2.desc_cliente is None
        assert output2.desc_colaborador is None
        assert output2.desc_conta_bancaria is None
        assert output2.desc_status is None
        assert output2.desc_filial is None

    def test_nao_deve_consultar_uma_contas_pagar_nao_cadastrada(self, connection):
        repository = ContasPagarRepositoryDataBase(connection)
        output = repository.consultar(-1)
        assert output is None

class TestAprovar:
    def test_deve_aprovar_uma_contas_pagar(self, connection, get_ct_pc):
        repository = ContasPagarRepositoryDataBase(connection)
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=150.5, 
                                   data_vencimento=datetime(2024, 5, 10), 
                                   documento="DOC-TESTE-007",
                                   id_centro_custo=get_ct_pc["ct_id"],
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        repository.lancar(contas_pagar, ID_USUARIO)
        filtros = FiltrosContasPagar({
            "data_ini_vencimento": datetime(2024, 5, 10),
            "data_fim_vencimento": datetime(2024, 5, 10),
            "documento": contas_pagar.documento,
            "centro_custo": contas_pagar.id_centro_custo,
            "plano_contas": contas_pagar.id_plano_contas,
            "id_cliente": -1,
            "id_colaborador": -1,
        })
        output = repository.consultar_varios(filtros)
        if output is None:
            assert False
        id = output[0].id
        aprovado = True
        output = repository.aprovar(id, aprovado, ID_USUARIO)
        output2 = repository.consultar(id)
        repository.excluir(id)
        assert output is True
        assert output2 is not None
        assert output2.aprovado is True

    def test_deve_reprovar_uma_contas_pagar(self, connection, get_ct_pc):
        repository = ContasPagarRepositoryDataBase(connection)
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=150.5, 
                                   data_vencimento=datetime(2024, 5, 10), 
                                   documento="DOC-TESTE-007",
                                   id_centro_custo=get_ct_pc["ct_id"],
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        repository.lancar(contas_pagar, ID_USUARIO)
        filtros = FiltrosContasPagar({
            "data_ini_vencimento": datetime(2024, 5, 10),
            "data_fim_vencimento": datetime(2024, 5, 10),
            "documento": contas_pagar.documento,
            "centro_custo": contas_pagar.id_centro_custo,
            "plano_contas": contas_pagar.id_plano_contas,
            "id_cliente": -1,
            "id_colaborador": -1,
        })
        output = repository.consultar_varios(filtros)
        if output is None:
            assert False
        id = output[0].id
        aprovado = False
        output = repository.aprovar(id, aprovado, ID_USUARIO)
        output2 = repository.consultar(id)
        repository.excluir(id)
        assert output is True
        assert output2 is not None
        assert output2.aprovado is False

class TestBaixar:
    def test_deve_baixar_uma_contas_pagar(self, connection, get_ct_pc, get_conta_bancaria):
        repository = ContasPagarRepositoryDataBase(connection)
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=150.5, 
                                   data_vencimento=datetime(2024, 5, 10), 
                                   documento="DOC-TESTE-009",
                                   id_centro_custo=get_ct_pc["ct_id"],
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        repository.lancar(contas_pagar, ID_USUARIO)
        filtros = FiltrosContasPagar({
            "data_ini_vencimento": datetime(2024, 5, 10),
            "data_fim_vencimento": datetime(2024, 5, 10),
            "documento": contas_pagar.documento,
            "centro_custo": contas_pagar.id_centro_custo,
            "plano_contas": contas_pagar.id_plano_contas,
            "id_cliente": -1,
            "id_colaborador": -1,
        })
        output = repository.consultar_varios(filtros)
        if output is None:
            assert False
        id_conta_bancaria = get_conta_bancaria
        id = output[0].id
        data_pagamento = datetime(2024, 5, 8)
        valor_pago = 150.5
        output = repository.baixar(id, 
                                   data_pagamento, 
                                   id_conta_bancaria, 
                                   valor_pago, 
                                   ID_USUARIO
                                  )
        output2 = repository.consultar(id)
        repository.excluir(id)
        assert output is True
        assert output2 is not None
        assert output2.data_pagamento == data_pagamento
        assert output2.id_conta_bancaria == id_conta_bancaria
        assert output2.valor_pagamento == valor_pago
        assert output2.usuario_baixa == ID_USUARIO

class TestAlterarStatus:
    def test_deve_alterar_o_status_de_uma_contas_pagar(self, connection, get_ct_pc, get_status):
        repository = ContasPagarRepositoryDataBase(connection)
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=150.5, 
                                   data_vencimento=datetime(2024, 5, 10), 
                                   documento="DOC-TESTE-010",
                                   id_centro_custo=get_ct_pc["ct_id"],
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        repository.lancar(contas_pagar, ID_USUARIO)
        filtros = FiltrosContasPagar({
            "data_ini_vencimento": datetime(2024, 5, 10),
            "data_fim_vencimento": datetime(2024, 5, 10),
            "documento": contas_pagar.documento,
            "centro_custo": contas_pagar.id_centro_custo,
            "plano_contas": contas_pagar.id_plano_contas,
            "id_cliente": -1,
            "id_colaborador": -1,
        })
        output = repository.consultar_varios(filtros)
        if output is None:
            assert False
        id = output[0].id
        id_status = get_status
        output = repository.alterar_status(id, id_status, ID_USUARIO)
        output2 = repository.consultar(id)
        repository.excluir(id)
        assert output is True
        assert output2 is not None
        assert output2.id_status == id_status

class TestCancelarBaixa:
    def test_deve_cancelar_a_baixa_de_uma_contas_pagar(self, connection, get_ct_pc, get_conta_bancaria):
        repository = ContasPagarRepositoryDataBase(connection)
        contas_pagar = ContasPagar(id=-1, 
                                   descricao="teste", 
                                   valor=150.5, 
                                   data_vencimento=datetime(2024, 5, 10), 
                                   documento="DOC-TESTE-011",
                                   id_centro_custo=get_ct_pc["ct_id"],
                                   id_plano_contas=get_ct_pc["pl_id"]
                                  )
        repository.lancar(contas_pagar, ID_USUARIO)
        filtros = FiltrosContasPagar({
            "data_ini_vencimento": datetime(2024, 5, 10),
            "data_fim_vencimento": datetime(2024, 5, 10),
            "documento": contas_pagar.documento,
            "centro_custo": contas_pagar.id_centro_custo,
            "plano_contas": contas_pagar.id_plano_contas,
            "id_cliente": -1,
            "id_colaborador": -1,
        })
        output = repository.consultar_varios(filtros)
        if output is None:
            assert False
        id = output[0].id
        data_pagamento = datetime(2024, 5, 8)
        id_conta_bancaria = get_conta_bancaria
        valor_pago = 150.5
        repository.baixar(id, data_pagamento, id_conta_bancaria, valor_pago, ID_USUARIO)
        output2 = repository.cancelar_baixa(id, ID_USUARIO)
        output3 = repository.consultar(id)
        repository.excluir(id)
        assert output2 is True
        assert output3 is not None
        assert output3.data_pagamento is None
        assert output3.id_conta_bancaria is None
        assert output3.valor_pagamento is None
