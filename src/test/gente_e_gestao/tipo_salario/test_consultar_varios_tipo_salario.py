from src.domain.gente_e_gestao.tipo_salario.consultar_varios_tipo_salario import ConsultarVariosTipoSalario
from src.domain.gente_e_gestao.tipo_salario.tipo_salario import TipoSalario
from src.domain.gente_e_gestao.tipo_salario.tipo_salario_repository import TipoSalarioRepository


class MockTipoSalarioRepository(TipoSalarioRepository):
    def salvar(self, tipo_salario: TipoSalario, id_usuario: str) -> bool:
        return False
    
    def alterar(self, tipo_salario: TipoSalario, id_usuario: str) -> bool:
        return False
    
    def excluir(self, id:int) -> bool:
        return False
    
    def consultar(self, id: int, desc: str = '') -> TipoSalario | None:
        return None
    
    def consultar_varios(self) -> list[TipoSalario] | None:
        return None

def test_deve_consultar_varios_tipo_de_salario(monkeypatch):
    repository = MockTipoSalarioRepository()
    consultar_varios = ConsultarVariosTipoSalario(repository)
    def stub_consultar_varios():
        return [
            TipoSalario(1, "teste", True),
            TipoSalario(2, "teste2", True),
            TipoSalario(3, "teste3", False),
        ]
    monkeypatch.setattr(repository, "consultar_varios", stub_consultar_varios)
    output = consultar_varios.execute()
    assert isinstance(output, list)
    assert len(output) == 3

def test_nao_deve_consultar_varios_tipo_de_salario_nao_cadastrados():
    repository = MockTipoSalarioRepository()
    consultar_varios = ConsultarVariosTipoSalario(repository)
    output = consultar_varios.execute()
    assert isinstance(output, str)
    assert output == "Nenhum tipo de salário cadastrado"
