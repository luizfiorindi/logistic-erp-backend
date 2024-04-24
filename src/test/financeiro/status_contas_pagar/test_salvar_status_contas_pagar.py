import pytest
from src.domain.financeiro.status_contas_pagar.salvar_status_contas_pagar import SalvarStatusContasPagar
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
    
def test_deve_salvar_um_status_contas_pagar(repository, monkeypatch):
    salvar = SalvarStatusContasPagar(repository)
    def stub_salvar(*args, **kwargs):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    status_cp = StatusContasPagar(1, "teste", True)
    output = salvar.execute(status_cp, "")
    assert output is True

def test_nao_deve_salvar_um_status_contas_pagar_invalido(repository, monkeypatch):
    salvar = SalvarStatusContasPagar(repository)
    def stub_salvar(*args, **kwargs):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    status_cp = StatusContasPagar(1, "", True)
    output = salvar.execute(status_cp, "")
    assert isinstance(output, str)

def test_nao_deve_salvar_um_status_contas_pagar_com_erro_do_repository(repository):
    salvar = SalvarStatusContasPagar(repository)
    status_cp = StatusContasPagar(1, "teste", True)
    output = salvar.execute(status_cp, "")
    assert output == "Erro ao salvar status contas a pagar"
