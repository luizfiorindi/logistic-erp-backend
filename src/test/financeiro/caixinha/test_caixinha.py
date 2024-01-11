from src.domain.financeiro.caixinha.caixinha import Caixinha
from datetime import datetime


def test_deve_criar_um_caixinha_validado():
    caixinha = Caixinha(
        id=-1,
        descricao="caixinha teste",
        tipo="c",
        valor=10.25,
        data=datetime(2024, 1, 4),
        id_categoria=1,
        id_usuario="sistema",
    )
    assert caixinha.validar_dados() is None

def test_nao_deve_criar_um_caixinha_com_descricao_vazia():
    caixinha = Caixinha(
        id=-1,
        descricao="",
        tipo="c",
        valor=10.25,
        data=datetime(2024, 1, 4),
        id_categoria=1,
        id_usuario="sistema",
    )
    assert caixinha.validar_dados() == "Descrição é obrigatória"

def test_nao_deve_criar_um_caixinha_com_descricao_maior_que_50_caracteres():
    caixinha = Caixinha(
        id=-1,
        descricao="dasjdlkajsdçlkasjdkasjdlaskdhaslkdhasçldkjasldkjaslkdjsldjasçldjk",
        tipo="c",
        valor=10.25,
        data=datetime(2024, 1, 4),
        id_categoria=1,
        id_usuario="sistema",
    )
    assert caixinha.validar_dados() == "Descrição só pode ter até 50 caracteres"

def test_nao_deve_criar_um_caixinha_com_tipo_vazio():
    caixinha = Caixinha(
        id=-1,
        descricao="caixinha teste",
        tipo="",
        valor=10.25,
        data=datetime(2024, 1, 4),
        id_categoria=1,
        id_usuario="sistema",
    )
    assert caixinha.validar_dados() == "Tipo é obrigatório"

def test_nao_deve_criar_um_caixinha_com_tipo_invalido():
    caixinha = Caixinha(
        id=-1,
        descricao="caixinha teste",
        tipo="A",
        valor=10.25,
        data=datetime(2024, 1, 4),
        id_categoria=1,
        id_usuario="sistema",
    )
    assert caixinha.validar_dados() == "Tipo inválido"

def test_nao_deve_criar_um_caixinha_com_valor_zerado():
    caixinha = Caixinha(
        id=-1,
        descricao="caixinha teste",
        tipo="D",
        valor=0,
        data=datetime(2024, 1, 4),
        id_categoria=1,
        id_usuario="sistema",
    )
    assert caixinha.validar_dados() == "Valor deve ser maior que zero"