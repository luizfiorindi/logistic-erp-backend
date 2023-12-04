from src.domain.financeiro.centro_custo.centro_custo import CentroCusto


def test_deve_criar_um_centro_de_custo_e_validar_descricao():
    centro_custo = CentroCusto(id= -1, descricao="Centro Teste", ativo=True, id_usuario="")
    assert centro_custo.valida_descricao() is None

def test_nao_deve_validar_um_centro_de_custo_com_descricao_vazia():
    centro_custo = CentroCusto(id= -1, descricao="", ativo=True, id_usuario="")
    assert centro_custo.valida_descricao() == "Descrição é obrigatória"

def test_nao_deve_validar_um_centro_de_custo_com_descricao_maior_de_50_caracteres():
    descricao = "dalskdjçalkjdçaskldjçakldjasçkdjçaksjdçakjsdkasjdçkalsjdhhhdasdhlasjhdlaksjhddhsjal"
    centro_custo = CentroCusto(id= -1, descricao=descricao, ativo=True, id_usuario="")
    assert centro_custo.valida_descricao() == "Descrição deve ter até 50 caracteres"

