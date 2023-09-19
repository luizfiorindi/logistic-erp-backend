from src.domain.assets.assets import *


def test_deve_retornar_uma_data():
    data = get_data_atual()
    assert isinstance(data, datetime)


def test_deve_validar_um_email():
    email1 = "teste.email@teste.com"
    email2 = "teste_teste@teste.com.br"
    assert valida_email(email1) is True
    assert valida_email(email2) is True


def test_nao_deve_validar_um_email_invalido():
    email1 = "meuemail-invalido12@"
    email2 = "meuemaail@testecom"
    assert valida_email(email1) is False
    assert valida_email(email2) is False
