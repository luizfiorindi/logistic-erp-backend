import pytest
from src.domain.financeiro.status_contas_pagar.excluir_status_contas_pagar import ExcluirStatusContasPagar
from src.domain.financeiro.status_contas_pagar.status_contas_pagar import StatusContasPagar
from src.domain.financeiro.status_contas_pagar.status_contas_pagar_repository import StatusContasPagarRepository


class MockStatusContasPagarRepository(StatusContasPagarRepository):
    def salvar(self, status_cp: StatusContasPagar, id_usuario: str) -> bool:
        return False
    
    def alterar(self, status_cp: StatusContasPagar, id_usuario: str) -> bool:
        return False
    
    def excluir(self, id: int) -> bool:
        return False
    
    def consultar(self, id: int, descricao: str) -> StatusContasPagar | None:
        return None
    
    def consultar_varios(self) -> list[StatusContasPagar] | None:
        return None
    
@pytest.fixture
def repository():
    return MockStatusContasPagarRepository()

def test_deve_excluir_um_status_contas_pagar(repository, monkeypatch):
    excluir = ExcluirStatusContasPagar(repository)
    id = 1
    def stub_excluir(id):
        return True
    def stub_consultar(*args, **kwargs):
        return StatusContasPagar(1, "teste", True)
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = excluir.execute(id)
    assert output is True

def test_nao_deve_excluir_um_status_contas_pagar_nao_cadastrado(repository, monkeypatch):
    excluir = ExcluirStatusContasPagar(repository)
    id = 1
    def stub_excluir(id):
        return True
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    output = excluir.execute(id)
    assert output == "Status contas a pagar não cadastrado"

def test_nao_deve_excluir_um_status_contas_pagar_com_erro_do_repository(repository, monkeypatch):
    excluir = ExcluirStatusContasPagar(repository)
    id = 1
    def stub_consultar(*args, **kwargs):
        return StatusContasPagar(1, "teste", True)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = excluir.execute(id)
    assert output == "Erro ao excluir status contas a pagar"
