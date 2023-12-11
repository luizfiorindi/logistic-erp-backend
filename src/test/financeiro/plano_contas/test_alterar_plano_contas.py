from src.domain.financeiro.plano_contas.alterar_plano_contas import ALterarPlanoContas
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
    
def test_deve_alterar_um_plano_de_contas(monkeypatch):
    repository = MockPlanoContasRepository()
    alterar_plano_contas = ALterarPlanoContas(repository)
    def stub_alterar(plano_contas:PlanoContas):
        return True
    def stub_consultar(id:int):
        return True
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    plano_contas = PlanoContas(1, 1, "Centro teste", False, "SISTEMA")
    output = alterar_plano_contas.execute(plano_contas)
    assert output is True

def test_nao_deve_alterar_um_plano_de_contas_invalido(monkeypatch):
    repository = MockPlanoContasRepository()
    alterar_plano_contas = ALterarPlanoContas(repository)
    def stub_alterar(plano_contas:PlanoContas):
        return True
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    plano_contas = PlanoContas(1, 1, "", False, "SISTEMA")
    output = alterar_plano_contas.execute(plano_contas)
    assert isinstance(output, str)

def test_nao_deve_alterar_um_plano_de_contas_com_erro_do_repository(monkeypatch):
    repository = MockPlanoContasRepository()
    alterar_plano_contas = ALterarPlanoContas(repository)
    def stub_consultar(id:int):
        return True
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    plano_contas = PlanoContas(1, 1, "Plano teste", False, "SISTEMA")
    output = alterar_plano_contas.execute(plano_contas)
    assert output == "Erro ao alterar plano de contas"

def test_nao_deve_alterar_um_plano_de_contas_nao_cadastrado():
    repository = MockPlanoContasRepository()
    alterar_plano_contas = ALterarPlanoContas(repository)
    plano_contas = PlanoContas(-1, 1, "Plano teste", False, "SISTEMA")
    output = alterar_plano_contas.execute(plano_contas)
    assert output == "Plano de contas não cadastrado"
