from src.domain.financeiro.contas_bancaria.conta_bancaria import ContaBancaria


def test_deve_criar_uma_conta_bancaria_e_validar_descricao():
    conta_bancaria = ContaBancaria(None, 1, "Conta Pagamento", "0123", True)
    assert conta_bancaria.id == -1
    assert conta_bancaria.descricao == "Conta Pagamento"
    assert conta_bancaria.conta == "0123"
    assert conta_bancaria.ativo == True
    assert conta_bancaria.valida_descricao() is None

def test_deve_criar_uma_conta_bancaria_e_validar_conta():
    conta_bancaria = ContaBancaria(None, 1, "Conta Pagamento", "0123", True)
    assert conta_bancaria.id == -1
    assert conta_bancaria.descricao == "Conta Pagamento"
    assert conta_bancaria.conta == "0123"
    assert conta_bancaria.ativo == True
    assert conta_bancaria.valida_conta() is None

def test_nao_deve_validar_descricao_vazia():
    conta_bancaria = ContaBancaria(1, 1, "", "0123", True)
    assert conta_bancaria.valida_descricao() == "Descrição é obrigatória"

def test_nao_deve_validar_descricao_com_mais_de_100_caracteres():
    descricao = "dnalsdnlasdknalskdnlaksdjalskdjlaksjdlkasjdlaksjdlkasjdlaskjdlaskjdlkasjdlkajsdlkjaslkdjaslkdjlaskjdlaksjdlaksjdlaksjdlkasjdlkasjdlkasjdlaks"
    conta_bancaria = ContaBancaria(1, 1, descricao, "0123", True)
    assert conta_bancaria.valida_descricao() == "Descrição deve ter até 100 caracteres"

def test_nao_deve_validar_conta_vazia():
    conta_bancaria = ContaBancaria(1, 1, "Conta Pagamento", "", True)
    assert conta_bancaria.valida_conta() == "Conta é obrigatória"

def test_nao_deve_validar_conta_com_mais_de_20_caracteres():
    conta_bancaria = ContaBancaria(1, 1, "Conta Pagamento", "25235221422c25d2c44c2c", True)
    assert conta_bancaria.valida_conta() == "Conta deve ter até 20 carateres"