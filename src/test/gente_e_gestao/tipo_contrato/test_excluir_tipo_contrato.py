from src.domain.gente_e_gestao.tipo_contrato.excluir_tipo_contrato import ExcluirTipoContrato
from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato import TipoContrato
from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato_repository import TipoContratoRepository


class MockTipoContratoRepository(TipoContratoRepository):
    def salvar(self, tipo_contrato: TipoContrato, id_usuario:str) -> bool:
        return False
    
    def alterar(self, tipo_contrato: TipoContrato, id_usuario:str) -> bool:
        return False
    
    def excluir(self, id: int) -> bool:
        return False
    
    def consultar(self, id: int, desc: str = "") -> TipoContrato | None:
        return None
    
    def consultar_varios(self) -> list[TipoContrato] | None:
        return None
    
def test_deve_excluir_um_tipo_de_contrato_cadastrado(monkeypatch):
    repository = MockTipoContratoRepository()
    excluir = ExcluirTipoContrato(repository)
    tipo_contrato = TipoContrato(1, "teste", True)
    def stub_consultar(id):
        return tipo_contrato
    def stub_excluir(id):
        return True
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    output = excluir.execute(tipo_contrato.id)
    assert output is True

def test_nao_deve_excluir_um_tipo_de_contrato_nao_cadastrado(monkeypatch):
    repository = MockTipoContratoRepository()
    excluir = ExcluirTipoContrato(repository)
    tipo_contrato = TipoContrato(1, "teste", True)
    def stub_consultar(id):
        return None
    def stub_excluir(id):
        return True
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    output = excluir.execute(tipo_contrato.id)
    assert isinstance(output, str)
    assert output == "Tipo de contrato não cadastrado"

def test_nao_deve_excluir_um_tipo_de_contrato_com_erro_no_repository(monkeypatch):
    repository = MockTipoContratoRepository()
    excluir = ExcluirTipoContrato(repository)
    tipo_contrato = TipoContrato(1, "teste", True)
    def stub_consultar(id):
        return tipo_contrato
    def stub_excluir(id):
        return False
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    output = excluir.execute(tipo_contrato.id)
    assert isinstance(output, str)
    assert output == "Erro ao excluir tipo de contrato"