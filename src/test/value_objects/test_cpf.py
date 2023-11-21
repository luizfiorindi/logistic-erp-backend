from src.domain.value_objects.cpf import Cpf


def test_deve_validar_um_CPF_correto():
    cpf = Cpf("314.835.978-06").validate()
    assert cpf is True


def test_nao_deve_validar_um_CPF_errado():
    cpf = Cpf("21918381891").validate()
    assert cpf is False


def test_nao_deve_validar_um_CNPJ_com_numeros_iguais():
    cpf = Cpf("000000000").validate()
    assert cpf is False


def test_nao_deve_validar_um_CNPJ_com_tamanho_errado():
    cpf = Cpf("1234567890").validate()
    assert cpf is False
