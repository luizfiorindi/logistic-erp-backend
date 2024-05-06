from datetime import datetime
import pytest

from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository_mock import ContasPagarRepositoryMock
from src.domain.financeiro.contas_pagar.lancar_contas_pagar import LancarContasPagar

ID_USUARIO = "SISTEMA"

@pytest.fixture
def repository():
    return ContasPagarRepositoryMock()

def test_deve_lancar_uma_contas_pagar_validada(repository, monkeypatch):
    lancar = LancarContasPagar(repository)
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               documento="doc-001",
                               valor=230.35, 
                               data_vencimento=datetime(2024, 5, 10), 
                               id_centro_custo=1, 
                               id_plano_contas=1
                              )
    def stub_lancar(*args, **kwargs):
        return True
    monkeypatch.setattr(repository, "lancar", stub_lancar)
    output = lancar.execute(contas_pagar, ID_USUARIO)
    assert output is True

def test_nao_deve_lancar_uma_contas_pagar_invalida(repository, monkeypatch):
    lancar = LancarContasPagar(repository)
    contas_pagar = ContasPagar(id=1, 
                               descricao="",
                               documento="doc-001",
                               valor=230.35, 
                               data_vencimento=datetime(2024, 5, 10), 
                               id_centro_custo=1, 
                               id_plano_contas=1
                              )
    def stub_lancar(*args, **kwargs):
        return True
    monkeypatch.setattr(repository, "lancar", stub_lancar)
    output = lancar.execute(contas_pagar, ID_USUARIO)
    assert isinstance(output, str)
 
def test_nao_deve_lancar_uma_contas_pagar_com_erro_do_repository(repository):
    lancar = LancarContasPagar(repository)
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               documento="doc-001",
                               valor=230.35, 
                               data_vencimento=datetime(2024, 5, 10), 
                               id_centro_custo=1, 
                               id_plano_contas=1
                              )
    output = lancar.execute(contas_pagar, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Erro ao tentar lançar conta"
