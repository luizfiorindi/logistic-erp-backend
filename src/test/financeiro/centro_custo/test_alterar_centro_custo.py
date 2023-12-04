from src.domain.financeiro.centro_custo.alterar_centro_custo import AlterarCentroCusto
from src.domain.financeiro.centro_custo.centro_custo import CentroCusto
from src.domain.financeiro.centro_custo.centro_custo_repository import CentroCustoRepository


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
    
def test_deve_alterar_um_centro_de_custo(monkeypatch):
    respository = MockCentroCustoRepository()
    alterar_centro_custo = AlterarCentroCusto(respository)
    centro_custo = CentroCusto(1, "Teste", True, "sistema")
    def stub_alterar(centro_custo):
        return True
    def stub_consultar(id):
        return centro_custo
    monkeypatch.setattr(respository, "alterar", stub_alterar)
    monkeypatch.setattr(respository, "consultar", stub_consultar)
    output = alterar_centro_custo.execute(centro_custo)
    assert output is True

def test_nao_deve_alterar_um_centro_de_custo_nao_cadastrado(monkeypatch):
    respository = MockCentroCustoRepository()
    alterar_centro_custo = AlterarCentroCusto(respository)
    centro_custo = CentroCusto(1, "Teste", True, "sistema")
    def stub_alterar(centro_custo):
        return True
    monkeypatch.setattr(respository, "alterar", stub_alterar)
    output = alterar_centro_custo.execute(centro_custo)
    assert output == "Centro de custo não cadastrado"

def test_nao_deve_alterar_um_centro_de_custo_invalido(monkeypatch):
    respository = MockCentroCustoRepository()
    alterar_centro_custo = AlterarCentroCusto(respository)
    centro_custo = CentroCusto(1, "", True, "sistema")
    def stub_alterar(centro_custo):
        return True
    def stub_consultar(id):
        return centro_custo
    monkeypatch.setattr(respository, "alterar", stub_alterar)
    monkeypatch.setattr(respository, "consultar", stub_consultar)
    output = alterar_centro_custo.execute(centro_custo)
    assert isinstance(output, str)

def test_nao_deve_alterar_um_centro_de_custo_com_erro_do_repository(monkeypatch):
    respository = MockCentroCustoRepository()
    alterar_centro_custo = AlterarCentroCusto(respository)
    centro_custo = CentroCusto(1, "Teste", True, "sistema")
    def stub_alterar(centro_custo):
        return False
    def stub_consultar(id):
        return centro_custo
    monkeypatch.setattr(respository, "alterar", stub_alterar)
    monkeypatch.setattr(respository, "consultar", stub_consultar)
    output = alterar_centro_custo.execute(centro_custo)
    assert output == "Erro ao alterar centro de custo"