from src.domain.financeiro.plano_contas.plano_contas import PlanoContas


def test_deve_criar_um_plano_de_contas_validado():
    plano_contas = PlanoContas(1, 1, "Plano teste", True, "SISTEMA")
    assert plano_contas.id == 1
    assert plano_contas.id_centro_custo == 1
    assert plano_contas.descricao == "PLANO TESTE"
    assert plano_contas.ativo == True
    assert plano_contas.id_usuario == "SISTEMA"
    assert plano_contas.valida_descricao() == None

def test_nao_deve_validar_um_plano_de_contas_com_descricao_vazia():
    plano_contas = PlanoContas(1, 1, "", True, "SISTEMA")
    assert plano_contas.valida_descricao() == "Descrição é obrigatória"

def test_nao_deve_validar_um_plano_de_contas_com_descricao_maior_que_50_caracteres():
    descricao = "jlaskjdlaksjdlkashdlahsdhaskdjhaskdjhaskdjhakdjhakjdhkjahdkajhdkhk"
    plano_contas = PlanoContas(1, 1, descricao, True, "SISTEMA")
    assert plano_contas.valida_descricao() == "Descrição só pode ter até 50 caracteres"
