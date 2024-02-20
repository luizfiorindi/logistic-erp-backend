from src.domain.gente_e_gestao.tipo_conta.tipo_conta import TipoConta


def test_deve_criar_um_tipo_de_conta_validado():
    tipo_conta = TipoConta(1, "teste", True)
    assert tipo_conta.valida_descricao() is None
    assert tipo_conta.id == 1
    assert tipo_conta.descricao == "TESTE"
    assert tipo_conta.ativo == True

def test_nao_deve_criar_um_tipo_de_conta_com_descricao_vazia():
    tipo_conta = TipoConta(1, "", True)
    assert tipo_conta.valida_descricao() == "Descrição é obrigatória"

def test_nao_deve_criar_um_tipo_de_conta_com_descricao_com_mais_de_30_caracteres():
    tipo_conta = TipoConta(1, "dlçdldldkdldjfldldkdldkdldkdldhl", True)
    assert tipo_conta.valida_descricao() == "Descrição só pode ter até 30 caracteres"