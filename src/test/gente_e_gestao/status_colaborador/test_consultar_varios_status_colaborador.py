from src.domain.gente_e_gestao.status_colaborador.consultar_varios_status_colaborador import ConsultarVariosStatusColaborador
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

def test_deve_consultar_varios_status_colaborador(monkeypatch):
    repository = MockStatusColaboradorRepository()
    consultar_varios = ConsultarVariosStatusColaborador(repository)
    def stub_consultar_varios():
        return [
            StatusColaborador(1, "teste1", True, True),
            StatusColaborador(2, "teste2", True, True),
            StatusColaborador(3, "teste3", True, True),
        ]
    monkeypatch.setattr(repository, "consultar_varios", stub_consultar_varios)
    output = consultar_varios.execute()
    assert isinstance(output, list)
    assert len(output) == 3
    assert isinstance(output[0], StatusColaborador)

def test_nao_deve_consultar_varios_status_colaborador_nao_cadastrados():
    repository = MockStatusColaboradorRepository()
    consultar_varios = ConsultarVariosStatusColaborador(repository)
    output = consultar_varios.execute()
    assert output == "Nenhum status colaborador cadastrado"