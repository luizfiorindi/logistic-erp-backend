from datetime import datetime
import pytest

from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository_mock import ContasPagarRepositoryMock
from src.domain.financeiro.contas_pagar.excluir_contas_pagar import ExcluirContasPagar


@pytest.fixture
def repository():
    return ContasPagarRepositoryMock()

def test_deve_excluir_uma_contas_pagar(repository, monkeypatch):
    excluir = ExcluirContasPagar(repository)
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               documento="doc-001",
                               valor=230.35, 
                               data_vencimento=datetime(2024, 5, 10),
                               id_centro_custo=1,
                               id_plano_contas=1
                              )
    def stub_excluir(*args, **kwargs):
        return True
    def stub_consultar(*args, **kwargs):
        return contas_pagar
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = excluir.execute(contas_pagar.id)
    assert output is True

def test_nao_deve_excluir_uma_contas_pagar_nao_cadastrada(repository):
    excluir = ExcluirContasPagar(repository)
    id = 1
    output = excluir.execute(id)
    assert isinstance(output, str)
    assert output == "Conta não cadastrada"

def test_nao_deve_excluir_uma_contas_pagar_aprovada(repository, monkeypatch):
    excluir = ExcluirContasPagar(repository)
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
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = excluir.execute(contas_pagar.id)
    assert isinstance(output, str)
    assert output == "Conta aprovada, não pode ser excluída"

def test_nao_deve_excluir_uma_contas_pagar_baixada(repository, monkeypatch):
    excluir = ExcluirContasPagar(repository)
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               documento="doc-001",
                               valor=230.35, 
                               data_vencimento=datetime(2024, 5, 10),
                               id_centro_custo=1,
                               id_plano_contas=1,
                               data_pagamento=datetime(2024, 5, 1)
                              )
    def stub_consultar(*args, **kwargs):
        return contas_pagar
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = excluir.execute(contas_pagar.id)
    assert isinstance(output, str)
    assert output == "Conta baixada, não pode ser excluída"

def test_nao_deve_excluir_uma_contas_pagar_com_erro_do_repository(repository, monkeypatch):
    excluir = ExcluirContasPagar(repository)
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
    output = excluir.execute(contas_pagar.id)
    assert isinstance(output, str)
    assert output == "Erro ao excluir conta"