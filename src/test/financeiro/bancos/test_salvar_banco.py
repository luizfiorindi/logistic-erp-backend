from src.domain.financeiro.bancos.banco import Banco
from src.domain.financeiro.bancos.banco_repository import BancoRepository
from src.domain.financeiro.bancos.salvar_banco import SalvarBanco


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
    
def test_deve_salvar_um_banco(monkeypatch):
    repository = MockBancoRepository()
    salvar_banco = SalvarBanco(repository)
    def stub_salvar(banco: Banco) -> bool:
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    banco = Banco(341, "Banco Itaú SA", True)
    output = salvar_banco.execute(banco)
    assert output is True

def test_nao_deve_salvar_um_banco_invalido(monkeypatch):
    repository = MockBancoRepository()
    salvar_banco = SalvarBanco(repository)
    def stub_salvar(banco: Banco) -> bool:
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    banco = Banco(341, "", True)
    banco2 = Banco(341, "Banco inválido daljdaldjalkdjalkdjakljdakljdalskjdlakjdlkajdlkajdlkajdklajdklajdlkajdajkdlajdalskjdal", True)
    output = salvar_banco.execute(banco)
    output2 = salvar_banco.execute(banco2)
    assert isinstance(output, str)
    assert isinstance(output2, str)

def test_nao_deve_salvar_um_banco_com_erro_do_repository():
    repository = MockBancoRepository()
    salvar_banco = SalvarBanco(repository)
    banco = Banco(341, "Banco Itaú SA", True)
    output = salvar_banco.execute(banco)
    assert isinstance(output, str)