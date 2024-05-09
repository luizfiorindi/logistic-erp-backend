from datetime import datetime
import pytest

from src.domain.financeiro.contas_pagar.consultar_varios_contas_pagar import ConsultarVariosContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository import FiltrosContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository_mock import ContasPagarRepositoryMock


@pytest.fixture
def repository():
    return ContasPagarRepositoryMock()

filtros = FiltrosContasPagar({
    "documento":"",
    "data_ini_vencimento":datetime(2024, 4, 1),
    "data_fim_vencimento":datetime(2024, 5, 30),
    "centro_custo":1,
    "plano_contas":1,
    "id_cliente": -1,
    "id_colaborador": -1
})

def test_deve_consultar_varias_contas_pagar(repository, monkeypatch):
    consultar_varios = ConsultarVariosContasPagar(repository)
    contas_pagar = contas_pagar = ContasPagar(
                                    id=1, 
                                    descricao="teste",
                                    documento="doc-001",
                                    valor=230.35, 
                                    data_vencimento=datetime(2024, 5, 10),
                                    id_centro_custo=1, 
                                    id_plano_contas=1,
                                )
    contas_pagar_list = [
        contas_pagar,
        contas_pagar,
        contas_pagar,
    ]
    def stub_consultar_varios(*args, **kwargs):
        return contas_pagar_list
    monkeypatch.setattr(repository, "consultar_varios", stub_consultar_varios)
    output = consultar_varios.execute(filtros)
    assert isinstance(output, list)
    assert len(output) == 3

def test_nao_deve_consultar_varias_contas_pagar_nao_cadastradas(repository):
    consultar_varios = ConsultarVariosContasPagar(repository)
    output = consultar_varios.execute(filtros)
    assert isinstance(output, str)
    assert output == "Nenhuma conta cadastrada"
