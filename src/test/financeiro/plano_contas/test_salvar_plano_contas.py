from src.domain.financeiro.plano_contas.plano_contas import PlanoContas
from src.domain.financeiro.plano_contas.plano_contas_repository import PlanoContasRepository
from src.domain.financeiro.plano_contas.salvar_plano_contas import SalvarPlanoContas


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

def test_deve_salvar_um_plano_de_contas(monkeypatch):
    repository = MockPlanoContasRepository()
    salvar_plano_contas = SalvarPlanoContas(repository)
    def stub_salvar(planoContas: PlanoContas):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    plano_contas = PlanoContas(1, 1, "Plano teste", True, "Sistema")
    output = salvar_plano_contas.execute(plano_contas)
    assert output is True

def test_nao_deve_salvar_um_plano_de_contas_invalido(monkeypatch):
    repository = MockPlanoContasRepository()
    salvar_plano_contas = SalvarPlanoContas(repository)
    def stub_salvar(planoContas: PlanoContas):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    plano_contas = PlanoContas(1, 1, "", True, "Sistema")
    output = salvar_plano_contas.execute(plano_contas)
    assert isinstance(output, str)

def test_nao_deve_salvar_um_plano_de_contas_com_erro_do_repository():
    repository = MockPlanoContasRepository()
    salvar_plano_contas = SalvarPlanoContas(repository)
    plano_contas = PlanoContas(1, 1, "Plano teste", True, "Sistema")
    output = salvar_plano_contas.execute(plano_contas)
    assert output == "Erro ao salvar plano de contas"