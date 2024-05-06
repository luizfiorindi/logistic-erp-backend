from datetime import datetime
import pytest

from src.domain.financeiro.contas_pagar.consultar_contas_pagar import ConsultarContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository_mock import ContasPagarRepositoryMock

@pytest.fixture
def repository():
    return ContasPagarRepositoryMock()

def test_deve_consultar_uma_contas_pagar(repository, monkeypatch):
    consultar = ConsultarContasPagar(repository)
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
    output = consultar.execute(contas_pagar.id)
    assert isinstance(output, ContasPagar)
    
def test_nao_deve_consultar_uma_contas_pagar_nao_cadastrada(repository, monkeypatch):
    consultar = ConsultarContasPagar(repository)
    output = consultar.execute(1)
    assert isinstance(output, str)
    assert output == "Conta não cadastrada"
