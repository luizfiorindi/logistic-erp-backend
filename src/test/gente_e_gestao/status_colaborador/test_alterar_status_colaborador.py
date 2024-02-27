from src.domain.gente_e_gestao.status_colaborador.alterar_status_colaborador import AlterarStatusColaborador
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
    
def test_deve_alterar_um_status_colaborador(monkeypatch):
    repository = MockStatusColaboradorRepository()
    alterar = AlterarStatusColaborador(repository)
    def stub_alterar(stc, id):
        return True
    def stub_consultar(id):
        return StatusColaborador(1, "teste", True, True)
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    status_colaborador = StatusColaborador(1, "teste", True, True)
    output = alterar.execute(status_colaborador, "SISTEMA")
    assert output is True

def test_nao_deve_alterar_um_status_colaborador_com_descricao_invalida(monkeypatch):
    repository = MockStatusColaboradorRepository()
    alterar = AlterarStatusColaborador(repository)
    def stub_alterar(stc, id):
        return True
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    status_colaborador = StatusColaborador(1, "", True, True)
    output = alterar.execute(status_colaborador, "SISTEMA")
    assert isinstance(output, str)

def test_nao_deve_alterar_um_status_colaborador_com_erro_do_repository(monkeypatch):
    repository = MockStatusColaboradorRepository()
    alterar = AlterarStatusColaborador(repository)
    def stub_consultar(id):
        return StatusColaborador(1, "teste", True, True)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    status_colaborador = StatusColaborador(1, "teste", True, True)
    output = alterar.execute(status_colaborador, "SISTEMA")
    assert output == "Erro ao alterar status colaborador"

def test_nao_deve_alterar_um_status_colaborador_nao_cadastrado(monkeypatch):
    repository = MockStatusColaboradorRepository()
    alterar = AlterarStatusColaborador(repository)
    def stub_alterar(stc, id):
        return True
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    status_colaborador = StatusColaborador(1, "teste", True, True)
    output = alterar.execute(status_colaborador, "SISTEMA")
    assert output == "Status Colaborador não cadastrado"