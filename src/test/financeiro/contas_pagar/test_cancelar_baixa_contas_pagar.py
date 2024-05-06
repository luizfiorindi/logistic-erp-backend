from datetime import datetime
import pytest

from src.domain.financeiro.contas_pagar.cancelar_baixa_contas_pagar import CancelarBaixaContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository_mock import ContasPagarRepositoryMock


ID_USUARIO = "SISTEMA"

@pytest.fixture
def repository():
    return ContasPagarRepositoryMock()

def test_deve_cancelar_uma_baixa_contas_pagar(repository, monkeypatch):
    cancelar_baixa = CancelarBaixaContasPagar(repository)
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               documento="doc-001",
                               valor=230.35, 
                               data_vencimento=datetime(2024, 5, 10),
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               aprovado=True,
                               data_pagamento=datetime(2024, 5, 3)
                              )
    def stub_consultar(*args, **kwargs):
        return contas_pagar
    def stub_cancelar_baixa(*args, **kwargs):
        return True
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    monkeypatch.setattr(repository, "cancelar_baixa", stub_cancelar_baixa)
    output = cancelar_baixa.execute(contas_pagar.id, ID_USUARIO)
    assert output is True

def test_nao_deve_cancelar_uma_baixa_contas_pagar_nao_cadastrada(repository):
    cancelar_baixa = CancelarBaixaContasPagar(repository)
    output = cancelar_baixa.execute(1, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Conta não cadastrada"

def test_nao_deve_cancelar_uma_baixa_contas_pagar_nao_baixada(repository, monkeypatch):
    cancelar_baixa = CancelarBaixaContasPagar(repository)
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               documento="doc-001",
                               valor=230.35, 
                               data_vencimento=datetime(2024, 5, 10),
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               aprovado=True,
                              )
    def stub_consultar(*args, **kwargs):
        return contas_pagar
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = cancelar_baixa.execute(contas_pagar.id, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Conta não baixada"

def test_nao_deve_cancelar_uma_baixa_contas_pagar_com_erro_do_repository(repository, monkeypatch):
    cancelar_baixa = CancelarBaixaContasPagar(repository)
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               documento="doc-001",
                               valor=230.35, 
                               data_vencimento=datetime(2024, 5, 10),
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               aprovado=True,
                               data_pagamento=datetime(2024, 5, 2)
                              )
    def stub_consultar(*args, **kwargs):
        return contas_pagar
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = cancelar_baixa.execute(1, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Erro ao cancelar baixa da conta"
    