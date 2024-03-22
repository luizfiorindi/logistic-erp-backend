from src.domain.gente_e_gestao.tipo_salario.salvar_tipo_salario import SalvarTipoSalario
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
    
ID_USUARIO = "SISTEMA"

def test_deve_salvar_um_tipo_de_salario(monkeypatch):
    repository = MockTipoSalarioRepository()
    salvar = SalvarTipoSalario(repository)
    tipo_salario = TipoSalario(1, "teste", True)
    def stub_salvar(tipo_salario, id_usuario):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    assert salvar.execute(tipo_salario, ID_USUARIO) is True

def test_nao_deve_salvar_um_tipo_de_salario_com_dados_invalidos(monkeypatch):
    repository = MockTipoSalarioRepository()
    salvar = SalvarTipoSalario(repository)
    tipo_salario = TipoSalario(1, "", True)
    def stub_salvar(tipo_salario, id_usuario):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    output = salvar.execute(tipo_salario, ID_USUARIO)
    assert isinstance(output, str)

def test_nao_deve_salvar_um_tipo_de_salario_para_erro_no_repository():
    repository = MockTipoSalarioRepository()
    salvar = SalvarTipoSalario(repository)
    tipo_salario = TipoSalario(1, "teste", True)
    output = salvar.execute(tipo_salario, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Erro ao salvar tipo de salário"