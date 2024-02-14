from src.domain.gente_e_gestao.genero.genero import Genero


def test_deve_criar_um_genero_validado():
    genero = Genero(1, "Teste", True)
    assert genero.valida_descricao() == None
    assert genero.id == 1
    assert genero.descricao == "TESTE"
    assert genero.ativo == True

def test_nao_deve_criar_um_genero_com_descricao_vazia():
    genero = Genero(1, '', False)
    assert genero.valida_descricao() == "Descrição é obrigatória"

def test_nao_deve_criar_um_genero_com_descricao_maior_que_30_caracteres():
    genero = Genero(1, "ldakjdlakjdlaskjdlaksjdlaksjddfçdskç", False)
    assert genero.valida_descricao() == "Descrição só pode ter até 30 caracteres"