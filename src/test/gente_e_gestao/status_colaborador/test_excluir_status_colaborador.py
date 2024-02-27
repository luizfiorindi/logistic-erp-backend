from src.domain.gente_e_gestao.status_colaborador.excluir_status_colaborador import ExcluirStatusColaborador
from src.domain.gente_e_gestao.status_colaborador.status_colaborador import StatusColaborador
from src.domain.gente_e_gestao.status_colaborador.status_colaborador_repository import StatusColaboradorRepository


class MockStatusColaboradorRepository(StatusColaboradorRepository):
    def salvar(self, status_colaborador: StatusColaborador, id_usuario: str) -> bool:
        return False
    
    def alterar(self, status_colaborador: StatusColaborador, id_usuario: str) -> bool:
        return False
    
    def excluir(self, id: int) -> bool:
        return False
    
    def consultar(self, id: int, desc: str = "") -> StatusColaborador | None:
        return None
    
    def consultar_varios(self) -> list[StatusColaborador] | None:
        return None
    
def test_deve_excluir_um_status_colaborador(monkeypatch):
    repository = MockStatusColaboradorRepository()
    excluir = ExcluirStatusColaborador(repository)
    def stub_excluir(id):
        return True
    def stub_consultar(id):
        return StatusColaborador(1, "teste", True, True)
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = excluir.execute(1)
    assert output is True

def test_nao_deve_excluir_um_status_colaborador_nao_cadastrado(monkeypatch):
    repository = MockStatusColaboradorRepository()
    excluir = ExcluirStatusColaborador(repository)
    def stub_excluir(id):
        return True
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    output = excluir.execute(1)
    assert output == "Status colaborador não cadastrado"

def test_nao_deve_excluir_um_status_colaborador_com_erro_do_repository(monkeypatch):
    repository = MockStatusColaboradorRepository()
    excluir = ExcluirStatusColaborador(repository)
    def stub_consultar(id):
        return StatusColaborador(1, "teste", True, True)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = excluir.execute(1)
    assert output == "Erro ao excluir status colaborador"