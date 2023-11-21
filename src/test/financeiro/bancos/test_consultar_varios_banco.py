from src.domain.financeiro.bancos.banco import Banco
from src.domain.financeiro.bancos.banco_repository import BancoRepository
from src.domain.financeiro.bancos.consultar_varios_banco import ConsultarVariosBanco


class MockBancoRepository(BancoRepository):
    def salvar(self, banco: Banco) -> bool:
        return False
    
    def alterar(self, banco: Banco) -> bool:
        return False
    
    def consultar(self, id: int) -> Banco | None:
        return None
    
    def consultar_varios(self) -> list[Banco] | None:
        return None
    
    def excluir(self, id: int) -> bool:
        return False

def test_deve_consultar_varios_bancos(monkeypatch):
    repository = MockBancoRepository()
    consultar_varios_banco = ConsultarVariosBanco(repository)
    def stub_consultar_varios():
        bancos = []
        itau = Banco(341, "Banco Itau SA", True)
        brasil = Banco(1, "Banco do Brasil S.A.", True)
        bancos.append(itau)
        bancos.append(brasil)
        return bancos
    monkeypatch.setattr(repository, "consultar_varios", stub_consultar_varios)
    output = consultar_varios_banco.execute()
    assert isinstance(output, list)
    assert output[0].id == 341
    assert output[0].nome == "Banco Itau SA"
    assert output[1].id == 1
    assert output[1].nome == "Banco do Brasil S.A."

def test_nao_deve_consultar_nenhum_banco():
    repository = MockBancoRepository()
    consultar_varios_banco = ConsultarVariosBanco(repository)
    output = consultar_varios_banco.execute()
    assert isinstance(output, str)