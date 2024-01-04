from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha import CategoriaCaixinha


def test_deve_criar_uma_categoria_validada():
    categoria = CategoriaCaixinha(1, "Categoria teste", True, "sistema")
    assert categoria.id == 1
    assert categoria.descricao == "CATEGORIA TESTE"
    assert categoria.id_usuario == "SISTEMA"
    assert categoria.ativo == True
    assert categoria.valida_descricao() is None

def test_nao_deve_criar_uma_categoria_com_descricao_vazia():
    categoria = CategoriaCaixinha(1, '', True, "sistema")
    assert categoria.valida_descricao() == "Descrição é obrigatória"

def test_nao_deve_criar_uma_categoria_com_descricao_com_mais_de_50_caracteres():
    desc = "daskdjaçslkdjaçskldjçashdasjkhdlkasjhdlaksjdhasjhdlkajhdasjhdasjhdlakjshdlasjhdlasjkhdlaskjh"
    categoria = CategoriaCaixinha(1, desc, True, "sistema")
    assert categoria.valida_descricao() == "Descrição só pode ter até 50 caracteres"