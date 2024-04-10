from src.domain.gente_e_gestao.colaborador.colaborador import Colaborador
from src.domain.gente_e_gestao.colaborador.colaborador_repository import ColaboradorRepository
from src.domain.gente_e_gestao.colaborador.consultar_varios_colaborador import ConsultarColaboradorFiltros, ConsultarVariosColaborador


class MockColaboradorRepository(ColaboradorRepository):
    def salvar(self, colaborador: Colaborador, id_usuario: str) -> bool:
        return False
    
    def alterar(self, colaborador: Colaborador, id_usuario: str) -> bool:
        return False
    
    def excluir(self, id: int) -> bool:
        return False
    
    def consultar(self, id: int) -> Colaborador | None:
        return None
    
    def consultar_varios(self, cpf: str | None = None, nome: str | None = None, id_status: int | None = None) -> list[Colaborador] | None:
        return None

def test_deve_consultar_varios_colaboradores(monkeypatch):
    repository = MockColaboradorRepository()
    consultar_varios = ConsultarVariosColaborador(repository)
    def stub_consultar_varios(cpf, nome, id_status):
        return [
            Colaborador(),
            Colaborador(),
            Colaborador(),
        ]
    monkeypatch.setattr(repository, "consultar_varios", stub_consultar_varios)
    filtros = ConsultarColaboradorFiltros({
        "cpf": None,
        "nome": "teste",
        "id_status": None
    })
    output = consultar_varios.execute(filtros)
    assert isinstance(output, list)
    assert len(output) == 3

def test_nao_deve_consultar_varios_colaboradores_nao_cadastrados():
    repository = MockColaboradorRepository()
    consultar_varios = ConsultarVariosColaborador(repository)
    filtros = ConsultarColaboradorFiltros({
        "cpf": None,
        "nome": "teste",
        "id_status": None
    })
    output = consultar_varios.execute(filtros)
    assert isinstance(output, str)
    assert output == "Nenhum colaborador encontrato"
