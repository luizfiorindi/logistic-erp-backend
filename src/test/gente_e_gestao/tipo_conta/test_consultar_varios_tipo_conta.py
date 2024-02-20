from src.domain.gente_e_gestao.tipo_conta.consultar_varios_tipo_conta import ConsultarVariosTipoConta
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

def test_deve_consultar_varios_tipo_de_conta(monkeypatch):
    repository = MockRepositoryTipoConta()
    consultar_varios = ConsultarVariosTipoConta(repository)
    def stub_consultar_varios():
        return [
            TipoConta(1, "teste1", True),
            TipoConta(2, "teste2", False),
            TipoConta(3, "teste3", True)
        ]
    monkeypatch.setattr(repository, "consultar_varios", stub_consultar_varios)
    output = consultar_varios.execute()
    assert isinstance(output, list)
    assert len(output) == 3
    
def test_nao_deve_consultar_varios_tipo_de_conta():
    repository = MockRepositoryTipoConta()
    consultar_varios = ConsultarVariosTipoConta(repository)
    output = consultar_varios.execute()
    assert output == "Nenhum tipo de conta cadastrado"