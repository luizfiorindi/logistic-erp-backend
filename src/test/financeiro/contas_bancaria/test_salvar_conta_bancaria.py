from src.domain.financeiro.contas_bancaria.conta_bancaria import ContaBancaria
from src.domain.financeiro.contas_bancaria.conta_bancaria_repository import ContaBancariaRepository
from src.domain.financeiro.contas_bancaria.salvar_conta_bancaria import SalvarContaBancaria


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
    
def test_deve_salvar_uma_conta_bancaria(monkeypatch):
    repository = MockContaBancariaRepository()
    salvar_conta_bancaria = SalvarContaBancaria(repository)
    def stub_salvar(conta_bancaria:ContaBancaria) -> bool:
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    conta_bancaria = ContaBancaria(None, 341, "Conta Itaú", "0123-6", True)
    output = salvar_conta_bancaria.execute(conta_bancaria)
    assert output is True

def test_nao_deve_salvar_uma_conta_bancaria_sem_descricao(monkeypatch):
    repository = MockContaBancariaRepository()
    salvar_conta_bancaria = SalvarContaBancaria(repository)
    def stub_salvar(conta_bancaria:ContaBancaria) -> bool:
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    conta_bancaria = ContaBancaria(None, 341, "", "0123-6", True)
    output = salvar_conta_bancaria.execute(conta_bancaria)
    assert isinstance(output, str)

def test_nao_deve_salvar_uma_conta_bancaria_sem_conta(monkeypatch):
    repository = MockContaBancariaRepository()
    salvar_conta_bancaria = SalvarContaBancaria(repository)
    def stub_salvar(conta_bancaria:ContaBancaria) -> bool:
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    conta_bancaria = ContaBancaria(None, 341, "Conta Itaú", "", True)
    output = salvar_conta_bancaria.execute(conta_bancaria)
    assert isinstance(output, str)

def test_nao_deve_salvar_uma_conta_com_erro_do_repository():
    repository = MockContaBancariaRepository()
    salvar_conta_bancaria = SalvarContaBancaria(repository)
    conta_bancaria = ContaBancaria(None, 341, "Conta Itaú", "0123-6", True)
    output = salvar_conta_bancaria.execute(conta_bancaria)
    assert output == "Erro ao salvar conta bancária"