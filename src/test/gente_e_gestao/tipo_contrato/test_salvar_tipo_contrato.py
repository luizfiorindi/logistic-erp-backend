from src.domain.gente_e_gestao.tipo_contrato.salvar_tipo_contrato import SalvarTipoContrato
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
    
ID_USUARIO = "SISTEMA"
    
def test_deve_salvar_um_tipo_de_contrato_validado(monkeypatch):
    repository = MockTipoContratoRepository()
    salvar = SalvarTipoContrato(repository)
    def stub_salvar(tc,id_usuario):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    tipo_contrato = TipoContrato(1, "teste", True)
    output = salvar.execute(tipo_contrato, ID_USUARIO)
    assert output is True

def test_nao_deve_salvar_um_tipo_de_contrato_invalido(monkeypatch):
    repository = MockTipoContratoRepository()
    salvar = SalvarTipoContrato(repository)
    def stub_salvar(tc,id_usuario):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    tipo_contrato = TipoContrato(1, "", True)
    output = salvar.execute(tipo_contrato, ID_USUARIO)
    assert isinstance(output, str)

def test_nao_deve_salvar_um_tipo_de_contrato_com_erro_no_repository():
    repository = MockTipoContratoRepository()
    salvar = SalvarTipoContrato(repository)
    tipo_contrato = TipoContrato(1, "teste", True)
    output = salvar.execute(tipo_contrato, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Erro ao salvar tipo de contrato"