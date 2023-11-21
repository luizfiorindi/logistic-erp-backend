from src.domain.financeiro.bancos.alterar_banco import AlterarBanco
from src.domain.financeiro.bancos.banco import Banco
from src.domain.financeiro.bancos.banco_repository import BancoRepository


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
    
def test_deve_alterar_um_banco(monkeypatch):
    repository = MockBancoRepository()
    alterar_banco = AlterarBanco(repository)
    def stub_consultar(id:str):
        if id == 341:
            banco = Banco(341, "Banco Itaú SA", True)
            return banco
        return None
    def stub_alterar(banco:Banco):
        return True
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    banco = Banco(341, "Itaú SA", True)
    output = alterar_banco.execute(banco)
    assert output is True

def test_nao_deve_alterar_um_banco_inexistente(monkeypatch):
    repository = MockBancoRepository()
    alterar_banco = AlterarBanco(repository)
    def stub_consultar(id:str):
        if id == 341:
            banco = Banco(341, "Banco Itaú SA", True)
            return banco
        return None
    def stub_alterar(banco:Banco):
        return True
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    banco = Banco(000, "Itaú SA", True)
    output = alterar_banco.execute(banco)
    assert isinstance(output, str)

def test_nao_deve_alterar_um_banco_com_erro_do_repository(monkeypatch):
    repository = MockBancoRepository()
    alterar_banco = AlterarBanco(repository)
    def stub_consultar(id:str):
        if id == 341:
            banco = Banco(341, "Banco Itaú SA", True)
            return banco
        return None
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    banco = Banco(341, "Itaú SA", True)
    output = alterar_banco.execute(banco)
    assert isinstance(output, str)
