from src.domain.gente_e_gestao.tipo_conta.salvar_tipo_conta import SalvarTipoConta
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
    
def test_deve_salvar_um_tipo_de_conta(monkeypatch):
    repository = MockRepositoryTipoConta()
    salvar = SalvarTipoConta(repository)
    def stub_salvar(tipo_conta, id_usuario):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)    
    tipo_conta = TipoConta(1, "teste", True)
    output = salvar.execute(tipo_conta, "SISTEMA")
    assert output is True

def test_nao_deve_salvar_um_tipo_de_conta_invalido(monkeypatch):
    repository = MockRepositoryTipoConta()
    salvar = SalvarTipoConta(repository)
    def stub_salvar(tipo_conta, id_usuario):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)    
    tipo_conta = TipoConta(1, "", True)
    output = salvar.execute(tipo_conta, "SISTEMA")
    assert isinstance(output, str)

def test_nao_deve_salvar_um_tipo_de_conta_com_erro_do_repository():
    repository = MockRepositoryTipoConta()
    salvar = SalvarTipoConta(repository)
    tipo_conta = TipoConta(1, "teste", True)
    output = salvar.execute(tipo_conta, "SISTEMA")
    assert output == "Erro ao salvar tipo de conta"
    