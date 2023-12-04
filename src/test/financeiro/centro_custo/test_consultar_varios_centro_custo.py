from src.domain.financeiro.centro_custo.centro_custo import CentroCusto
from src.domain.financeiro.centro_custo.centro_custo_repository import CentroCustoRepository
from src.domain.financeiro.centro_custo.consultar_varios_centro_custo import ConsultarVariosCentroCusto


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
    
def test_deve_consultar_varios_centro_de_custo(monkeypatch):
    repository = MockCentroCustoRepository()
    consultar_varios_cc = ConsultarVariosCentroCusto(repository)
    ccs = [CentroCusto(1, "Teste", True, ""), CentroCusto(2, "Teste 2", True, "")]
    def stub_consultar_varios():
        return ccs
    monkeypatch.setattr(repository, "consultar_varios", stub_consultar_varios)
    output = consultar_varios_cc.execute()
    assert isinstance(output, list)
    assert isinstance(output[0], CentroCusto)
    assert len(output) == 2

def test_nao_deve_consultar_varios_centro_de_custo_nao_cadastrados():
    repository = MockCentroCustoRepository()
    consultar_varios_cc = ConsultarVariosCentroCusto(repository)
    output = consultar_varios_cc.execute()
    assert output == "Nenhum centro de custo cadastrado"