from src.domain.financeiro.plano_contas.consultar_plano_contas import ConsultarPlanoContas
from src.domain.financeiro.plano_contas.plano_contas import PlanoContas
from src.domain.financeiro.plano_contas.plano_contas_repository import PlanoContasRepository


class MockPlanoContasRepository(PlanoContasRepository):
    def salvar(self, planoContas: PlanoContas) -> bool:
        return False
    
    def alterar(self, plano_contas: PlanoContas) -> bool:
        return False
    
    def excluir(self, id: int) -> bool:
        return False
    
    def consultar(self, id: int) -> PlanoContas | None:
        return None
    
    def consultar_varios(self) -> list[PlanoContas] | None:
        return None
    
def test_deve_consultar_um_plano_de_contas(monkeypatch):
    repository = MockPlanoContasRepository()
    consultar_plano_contas = ConsultarPlanoContas(repository)
    plano_contas = PlanoContas(1, 1, "", True, "")
    def stub_consultar(id:int):
        return plano_contas
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = consultar_plano_contas.execute(1)
    assert isinstance(output, PlanoContas)

def test_nao_deve_consultar_um_plano_de_contas_nao_cadastrado(monkeypatch):
    repository = MockPlanoContasRepository()
    consultar_plano_contas = ConsultarPlanoContas(repository)
    output = consultar_plano_contas.execute(1)
    assert output == "Plano de contas não cadastrado"