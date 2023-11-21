from src.domain.value_objects.cnpj import Cnpj


def test_deve_validar_um_CNPJ_correto():
    cnpj = Cnpj("11.617.219/0001-50").validate()
    assert cnpj is True


def test_nao_deve_validar_um_CNPJ_errado():
    cnpj = Cnpj("11.617.219/0001-51").validate()
    assert cnpj is False


def test_nao_deve_validar_um_CNPJ_com_numeros_iguais():
    cnpj = Cnpj("11111111111111").validate()
    assert cnpj is False


def test_nao_deve_validar_um_CNPJ_com_tamanho_errado():
    cnpj = Cnpj("123456789012345").validate()
    assert cnpj is False
