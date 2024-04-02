from src.domain.gente_e_gestao.tipo_contrato.consultar_varios_tipo_contrato import ConsultarVariosTipoContrato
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

def test_deve_consultar_varios_tipo_de_contrato(monkeypatch):
    repository = MockTipoContratoRepository()
    consultar_varios = ConsultarVariosTipoContrato(repository)
    tipo_contrato_list = [
        TipoContrato(1, "teste1", True),
        TipoContrato(2, "teste2", True),
        TipoContrato(3, "teste3", True)
    ]
    def stub_consultar_varios():
        return tipo_contrato_list
    monkeypatch.setattr(repository, "consultar_varios", stub_consultar_varios)
    output = consultar_varios.execute()
    assert isinstance(output, list)
    assert len(output) == 3

def test_nao_deve_consultar_varios_tipo_de_contrato_nao_cadastrados():
    repository = MockTipoContratoRepository()
    consultar_varios = ConsultarVariosTipoContrato(repository)
    output = consultar_varios.execute()
    assert isinstance(output,str)
    assert output == "Nenhum tipo de contrato cadastrado"
