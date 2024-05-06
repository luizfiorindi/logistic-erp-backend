from datetime import datetime
import pytest

from src.domain.financeiro.contas_pagar.baixar_contas_pagar import BaixarContasPagar, Input
from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository_mock import ContasPagarRepositoryMock


@pytest.fixture
def repository():
    return ContasPagarRepositoryMock()

input = Input({
    "id":1,
    "data_pagamento":datetime(2024, 5, 2),
    "id_conta_bancaria":1,
    "valor_pago":200.5,
    "id_usuario":"SISTEMA"
})

def test_deve_baixar_uma_contas_pagar(repository, monkeypatch):
    baixar = BaixarContasPagar(repository)
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               documento="doc-001",
                               valor=230.35, 
                               data_vencimento=datetime(2024, 5, 10),
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               aprovado=True
                              )
    def stub_consultar(*args, **kwargs):
        return contas_pagar
    def stub_baixar(*args, **kwargs):
        return True
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    monkeypatch.setattr(repository, "baixar", stub_baixar)
    output = baixar.execute(input)
    assert output is True

def test_nao_deve_baixar_uma_contas_pagar_nao_aprovada(repository, monkeypatch):
    baixar = BaixarContasPagar(repository)
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               documento="doc-001",
                               valor=230.35, 
                               data_vencimento=datetime(2024, 5, 10),
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               aprovado=False
                              )
    def stub_consultar(*args, **kwargs):
        return contas_pagar
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = baixar.execute(input)
    assert isinstance(output, str)
    assert output == "Conta não aprovada, não pode ser baixada"

def test_nao_deve_baixar_uma_contas_pagar_nao_cadastrada(repository):
    baixar = BaixarContasPagar(repository)
    output = baixar.execute(input)
    assert isinstance(output, str)
    assert output == "Conta não cadastrada"

def test_nao_deve_baixar_uma_contas_pagar_baixada(repository, monkeypatch):
    baixar = BaixarContasPagar(repository)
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
    output = baixar.execute(input)
    assert isinstance(output, str)
    assert output == "Conta já foi baixada"

def test_nao_deve_baixar_uma_contas_pagar_com_erro_do_repository(repository, monkeypatch):
    baixar = BaixarContasPagar(repository)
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
    output = baixar.execute(input)
    assert isinstance(output, str)
    assert output == "Erro ao baixar conta"