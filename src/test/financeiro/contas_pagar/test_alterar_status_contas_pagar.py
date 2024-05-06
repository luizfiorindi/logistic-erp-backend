from datetime import datetime
import pytest

from src.domain.financeiro.contas_pagar.alterar_status_contas_pagar import AlterarStatusContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository_mock import ContasPagarRepositoryMock


ID_USUARIO = "SISTEMA"

@pytest.fixture
def repository():
    return ContasPagarRepositoryMock()

def test_deve_alterar_um_status_contas_pagar(repository, monkeypatch):
    alterar_status = AlterarStatusContasPagar(repository)
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               documento="doc-001",
                               valor=230.35, 
                               data_vencimento=datetime(2024, 5, 10), 
                               id_centro_custo=1, 
                               id_plano_contas=1
                              )
    def stub_consultar(*args, **kwargs):
        return contas_pagar
    def stub_alterar_status(*args, **kwargs):
        return True
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    monkeypatch.setattr(repository, "alterar_status", stub_alterar_status)
    output = alterar_status.execute(contas_pagar.id, 1, ID_USUARIO)
    assert output is True

def test_nao_deve_alterar_um_status_contas_pagar_nao_cadastrada(repository):
    alterar_status = AlterarStatusContasPagar(repository)
    output = alterar_status.execute(1, 1, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Conta não cadastrada"

def test_nao_deve_alterar_um_status_contas_pagar_baixada(repository, monkeypatch):
    alterar_status = AlterarStatusContasPagar(repository)
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               documento="doc-001",
                               valor=230.35, 
                               data_vencimento=datetime(2024, 5, 10), 
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               data_pagamento=datetime(2024, 5, 3)
                              )
    def stub_consultar(*args, **kwargs):
        return contas_pagar
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = alterar_status.execute(contas_pagar.id, 1, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Conta baixada, não pode ser alterada"

def test_nao_deve_alterar_um_status_contas_pagar_com_erro_do_repository(repository, monkeypatch):
    alterar_status = AlterarStatusContasPagar(repository)
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               documento="doc-001",
                               valor=230.35, 
                               data_vencimento=datetime(2024, 5, 10), 
                               id_centro_custo=1, 
                               id_plano_contas=1,
                              )
    def stub_consultar(*args, **kwargs):
        return contas_pagar
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = alterar_status.execute(contas_pagar.id, 1, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Erro ao alterar status da conta"