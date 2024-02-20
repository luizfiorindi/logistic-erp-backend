from src.domain.gente_e_gestao.tipo_conta.alterar_tipo_conta import AlterarTipoConta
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

def test_deve_alterar_um_tipo_de_conta(monkeypatch):
    repository = MockRepositoryTipoConta()
    alterar = AlterarTipoConta(repository)
    def stub_alterar(tipo_conta, id_usuario):
        return True
    def stub_consultar(id):
        return TipoConta(1, "teste", True)
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    tipo_conta = TipoConta(1, "teste", True)
    output = alterar.execute(tipo_conta, "SISTEMA")
    assert output is True

def test_nao_deve_alterar_um_tipo_de_conta_invalida(monkeypatch):
    repository = MockRepositoryTipoConta()
    alterar = AlterarTipoConta(repository)
    def stub_alterar(tipo_conta, id_usuario):
        return True
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    tipo_conta = TipoConta(1, "", True)
    output = alterar.execute(tipo_conta, "SISTEMA")
    assert isinstance(output, str)

def test_nao_deve_alterar_um_tipo_de_conta_nao_cadastrado(monkeypatch):
    repository = MockRepositoryTipoConta()
    alterar = AlterarTipoConta(repository)
    def stub_alterar(tipo_conta, id_usuario):
        return True
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    tipo_conta = TipoConta(1, "teste", True)
    output = alterar.execute(tipo_conta, "SISTEMA")
    assert output == "Tipo de conta não cadastrado"

def test_nao_deve_alterar_um_tipo_de_conta_com_erro_do_repository(monkeypatch):
    repository = MockRepositoryTipoConta()
    alterar = AlterarTipoConta(repository)
    def stub_consultar(id):
        return TipoConta(1, "teste", True)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    tipo_conta = TipoConta(1, "teste", True)
    output = alterar.execute(tipo_conta, "SISTEMA")
    assert output == "Erro ao alterar tipo de conta"