from src.domain.financeiro.bancos.banco import Banco
from src.domain.financeiro.bancos.banco_repository import BancoRepository
from src.domain.financeiro.bancos.consultar_banco import ConsultarBanco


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
    
def test_deve_consultar_um_banco(monkeypatch):
    repository = MockBancoRepository()
    consultar_banco = ConsultarBanco(repository)
    def stub_consultar(id:int):
        if id == 341:
            banco = Banco(341, "Banco Itaú SA", True)
            return banco
        return None
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = consultar_banco.execute(341)
    assert isinstance(output, Banco)
    assert output.id == 341
    assert output.nome == "Banco Itaú SA"
    assert output.ativo == True

def test_nao_deve_consultar_um_banco_inexistente(monkeypatch):
    repository = MockBancoRepository()
    consultar_banco = ConsultarBanco(repository)
    def stub_consultar(id:int):
        if id == 341:
            banco = Banco(341, "Banco Itaú SA", True)
            return banco
        return None
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = consultar_banco.execute(237)
    assert isinstance(output, str)