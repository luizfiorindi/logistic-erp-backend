import pytest
from src.domain.financeiro.status_contas_pagar.consultar_varios_status_contas_pagar import ConsultarVariosStatusContasPagar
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

def test_deve_consultar_varios_status_contas_pagar(repository, monkeypatch):
    consultar_varios = ConsultarVariosStatusContasPagar(repository)
    def stub_consultar_varios():
        return [
            StatusContasPagar(1, "teste1", True),
            StatusContasPagar(2, "teste2", True),
            StatusContasPagar(3, "teste3", True),
        ]
    monkeypatch.setattr(repository, "consultar_varios", stub_consultar_varios)
    output = consultar_varios.execute()
    assert isinstance(output, list)
    assert len(output) == 3

def test_nao_deve_consultar_varios_status_contas_pagar_nao_cadastrados(repository):
    consultar_varios = ConsultarVariosStatusContasPagar(repository)
    output = consultar_varios.execute()
    assert output == "Nenhum status contas a pagar cadastrado"
