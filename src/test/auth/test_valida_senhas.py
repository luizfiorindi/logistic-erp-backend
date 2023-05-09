from src.domain.auth.valida_senhas import ValidaSenha

def test_deve_validar_uma_senha_valida():
    assert ValidaSenha.validar("@Autlog123") == True

def test_nao_deve_validar_uma_senha_invalida():
    assert ValidaSenha.validar("Autlog123") == False
