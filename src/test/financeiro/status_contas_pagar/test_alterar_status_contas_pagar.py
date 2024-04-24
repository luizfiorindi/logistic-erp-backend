import pytest
from src.domain.financeiro.status_contas_pagar.alterar_status_contas_pagar import AlterarStatusContasPagar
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

def test_deve_alterar_um_status_contas_pagar(repository, monkeypatch):
    alterar = AlterarStatusContasPagar(repository)
    status_cp = StatusContasPagar(1, "teste", True)
    def stub_alterar(*args, **kwargs):
        return True
    def stub_consultar(*args, **kwargs):
        return status_cp
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = alterar.execute(status_cp, "")
    assert output is True

def test_nao_deve_alterar_um_status_contas_pagar_invalido(repository, monkeypatch):
    alterar = AlterarStatusContasPagar(repository)
    status_cp = StatusContasPagar(1, "", True)
    def stub_alterar(*args, **kwargs):
        return True
    def stub_consultar(*args, **kwargs):
        return status_cp
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = alterar.execute(status_cp, "")
    assert isinstance(output, str)

def test_nao_deve_alterar_um_status_contas_pagar_nao_cadastrado(repository, monkeypatch):
    alterar = AlterarStatusContasPagar(repository)
    status_cp = StatusContasPagar(1, "teste", True)
    def stub_alterar(*args, **kwargs):
        return True
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    output = alterar.execute(status_cp, "")
    assert output == "Status contas a pagar não cadastrado"

def test_nao_deve_alterar_um_status_contas_pagar_com_erro_do_repository(repository, monkeypatch):
    alterar = AlterarStatusContasPagar(repository)
    status_cp = StatusContasPagar(1, "teste", True)
    def stub_consultar(*args, **kwargs):
        return status_cp
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = alterar.execute(status_cp, "")
    assert output == "Erro ao alterar status contas a pagar"
