from datetime import datetime
import pytest

from src.domain.financeiro.contas_pagar.aprovar_contas_pagar import AprovarContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository_mock import ContasPagarRepositoryMock


ID_USUARIO = "SISTEMA"

@pytest.fixture
def repository():
    return ContasPagarRepositoryMock()

def test_deve_aprovar_uma_contas_pagar(repository, monkeypatch):
    aprovar = AprovarContasPagar(repository)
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
    def stub_aprovar(*args, **kwargs):
        return True
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    monkeypatch.setattr(repository, "aprovar", stub_aprovar)
    output = aprovar.execute(contas_pagar.id, True, ID_USUARIO)
    assert output is True

def test_nao_deve_aprovar_uma_contas_pagar_nao_cadastrada(repository):
    aprovar = AprovarContasPagar(repository)
    id = 1
    output = aprovar.execute(id, True, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Conta não cadastrada"

def test_nao_deve_aprovar_uma_contas_pagar_baixada(repository, monkeypatch):
    aprovar = AprovarContasPagar(repository)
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
    output = aprovar.execute(contas_pagar.id, True, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Conta baixada, não pode ser alterada"

def test_nao_deve_aprovar_uma_contas_pagar_com_erro_do_repository(repository, monkeypatch):
    aprovar = AprovarContasPagar(repository)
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
    output = aprovar.execute(contas_pagar.id, True, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Erro ao aprovar conta"