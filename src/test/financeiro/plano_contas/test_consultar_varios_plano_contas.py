from src.domain.financeiro.plano_contas.consultar_varios_plano_contas import ConsultarVariosPlanoContas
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
    
def test_deve_consultar_varios_planos_de_contas(monkeypatch):
    repository = MockPlanoContasRepository()
    consultar_varios_plano_contas = ConsultarVariosPlanoContas(repository)
    planos_contas = [
        PlanoContas(1, 1, "", True , ""),
        PlanoContas(2, 1, "", True , ""),
        PlanoContas(2, 1, "", True , ""),
    ]
    def stub_consultar_varios():
        return planos_contas
    monkeypatch.setattr(repository, "consultar_varios", stub_consultar_varios)
    output = consultar_varios_plano_contas.execute()
    assert isinstance(output, list)
    assert isinstance(output[0], PlanoContas)
    assert len(output) == 3

def test_nao_deve_consultar_varios_planos_de_contas_nao_cadastrados():
    repository = MockPlanoContasRepository()
    consultar_varios_plano_contas = ConsultarVariosPlanoContas(repository)
    output = consultar_varios_plano_contas.execute()
    assert output == "Nenhum plano de contas cadastrado"