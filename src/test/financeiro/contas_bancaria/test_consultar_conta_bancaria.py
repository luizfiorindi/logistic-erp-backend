from src.domain.financeiro.contas_bancaria.consultar_conta_bancaria import ConsultarContaBancaria
from src.domain.financeiro.contas_bancaria.conta_bancaria import ContaBancaria
from src.domain.financeiro.contas_bancaria.conta_bancaria_repository import ContaBancariaRepository


class MockContaBancariaRepository(ContaBancariaRepository):
    def salvar(self, conta_bancaria: ContaBancaria) -> bool:
        return False
    
    def alterar(self, conta_bancaria: ContaBancaria) -> bool:
        return False
    
    def excluir(self, id: int) -> bool:
        return False
    
    def consultar(self, id: int) -> ContaBancaria | None:
        return None
    
    def consultar_varios(self) -> list[ContaBancaria] | None:
        return None

def test_deve_consultar_uma_conta_bancaria(monkeypatch):
    repository = MockContaBancariaRepository()
    consultar_conta_bancaria = ConsultarContaBancaria(repository)
    conta_bancaria = ContaBancaria(1, 341, "Banco Itaú", "0123-2", True)
    def stub_consultar(id:int) -> ContaBancaria | None:
        return conta_bancaria
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = consultar_conta_bancaria.execute(1)
    assert isinstance(output, ContaBancaria)

def test_nao_deve_consultar_uma_conta_bancaria_nao_cadastrada():
    repository = MockContaBancariaRepository()
    consultar_conta_bancaria = ConsultarContaBancaria(repository)
    output = consultar_conta_bancaria.execute(0)
    assert output == "Conta bancária não cadastrada"