from src.domain.gente_e_gestao.tipo_conta.excluir_tipo_conta import ExcluirTipoConta
from src.domain.gente_e_gestao.tipo_conta.tipo_conta import TipoConta
from src.domain.gente_e_gestao.tipo_conta.tipo_conta_repository import TipoContaRepository


class MockRepositoryTipoConta(TipoContaRepository):
    def salvar(self, tipo_conta: TipoConta, id_usuario: str) -> bool:
        return False
    
    def alterar(self, tipo_conta: TipoConta, id_usuario: str) -> bool:
        return False
    
    def excluir(self, id: int) -> bool:
        return False
    
    def consultar(self, id: int, desc: str = "") -> TipoConta | None:
        return None
    
    def consultar_varios(self) -> list[TipoConta] | None:
        return None
    
def test_deve_excluir_um_tipo_de_conta(monkeypatch):
    repository = MockRepositoryTipoConta()
    excluir = ExcluirTipoConta(repository)
    def stub_excluir(id):
        return True
    def stub_consultar(id):
        return TipoConta(1, "teste", True)
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = excluir.execute(1)
    assert output is True

def test_nao_deve_excluir_um_tipo_de_conta_nao_cadastrado(monkeypatch):
    repository = MockRepositoryTipoConta()
    excluir = ExcluirTipoConta(repository)
    def stub_excluir(id):
        return True
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    output = excluir.execute(1)
    assert output == "Tipo de conta não cadastrado"

def test_nao_deve_excluir_um_tipo_de_conta_com_erro_de_repository(monkeypatch):
    repository = MockRepositoryTipoConta()
    excluir = ExcluirTipoConta(repository)
    def stub_consultar(id):
        return TipoConta(1, "teste", True)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = excluir.execute(1)
    assert output == "Erro ao excluir tipo de conta"