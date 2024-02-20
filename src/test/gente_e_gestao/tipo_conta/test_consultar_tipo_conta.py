from src.domain.gente_e_gestao.tipo_conta.consultar_tipo_conta import ConsultarTipoConta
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

def test_deve_consultar_um_tipo_de_conta(monkeypatch):
    repository = MockRepositoryTipoConta()
    consultar = ConsultarTipoConta(repository)
    def stub_consultar(id, desc):
        return TipoConta(1, "teste", True)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = consultar.execute(1)
    assert isinstance(output, TipoConta)
    assert output.ativo == True
    assert output.id == 1
    assert output.descricao == "TESTE"

def test_nao_deve_consultar_um_tipo_de_conta_nao_cadastado(monkeypatch):
    repository = MockRepositoryTipoConta()
    consultar = ConsultarTipoConta(repository)
    output = consultar.execute(1)
    assert output == "Tipo de conta não cadastrado"