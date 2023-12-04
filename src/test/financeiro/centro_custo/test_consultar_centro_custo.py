from src.domain.financeiro.centro_custo.centro_custo import CentroCusto
from src.domain.financeiro.centro_custo.centro_custo_repository import CentroCustoRepository
from src.domain.financeiro.centro_custo.consultar_centro_custo import ConsultarCentroCusto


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
    
def test_deve_consultar_um_centro_de_custo(monkeypatch):
    repository = MockCentroCustoRepository()
    consultar_centro_custo = ConsultarCentroCusto(repository)
    cc = CentroCusto(1, "Teste", True, "sistema")
    def stub_consultar(id):
        return cc
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = consultar_centro_custo.execute(1)
    assert isinstance(output, CentroCusto)

def test_nao_deve_consultar_um_centro_de_custo_nao_cadastrado():
    repository = MockCentroCustoRepository()
    consultar_centro_custo = ConsultarCentroCusto(repository)
    output = consultar_centro_custo.execute(1)
    assert output == "Centro de custo não cadastrado"

