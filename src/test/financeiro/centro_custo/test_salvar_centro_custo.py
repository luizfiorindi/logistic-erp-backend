from src.domain.financeiro.centro_custo.centro_custo import CentroCusto
from src.domain.financeiro.centro_custo.centro_custo_repository import CentroCustoRepository
from src.domain.financeiro.centro_custo.salvar_centro_custo import SalvarCentroCusto


class MockCentroCustoRepository(CentroCustoRepository):
    def salvar(self, centro_custo: CentroCusto) -> bool:
        return False
    
    def alterar(self, centro_custo: CentroCusto) -> bool:
        return False
    
    def excluir(self, centro_custo: CentroCusto) -> bool:
        return False
    
    def consultar(self, id: int) -> CentroCusto | None:
        return None
    
    def consultar_varios(self) -> list[CentroCusto] | None:
        return None
    
def test_deve_salvar_um_centro_de_custo(monkeypatch):
    repository = MockCentroCustoRepository()
    salvar_centro_custo = SalvarCentroCusto(repository)
    def stub_salvar(centro_custo:CentroCusto):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    centro_custo = CentroCusto(1, "Teste", True, "sistema")
    output = salvar_centro_custo.execute(centro_custo)
    assert output is True

def test_nao_deve_salvar_um_centro_de_custo_invalido(monkeypatch):
    repository = MockCentroCustoRepository()
    salvar_centro_custo = SalvarCentroCusto(repository)
    def stub_salvar(centro_custo:CentroCusto):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    centro_custo = CentroCusto(1, "", True, "sistema")
    output = salvar_centro_custo.execute(centro_custo)
    assert isinstance(output, str)

def test_nao_deve_salvar_um_centro_de_custo_com_erro_do_repository():
    repository = MockCentroCustoRepository()
    salvar_centro_custo = SalvarCentroCusto(repository)
    centro_custo = CentroCusto(1, "Teste", True, "sistema")
    output = salvar_centro_custo.execute(centro_custo)
    assert output == "Erro ao salvar centro de custo"