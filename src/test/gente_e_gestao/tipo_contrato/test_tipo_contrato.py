from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato import TipoContrato


def test_deve_criar_um_tipo_de_contrato_validado():
    tipo_contrato = TipoContrato(1, 'teste', True)
    assert tipo_contrato.valida_descricao() is None
    assert tipo_contrato.id == 1
    assert tipo_contrato.descricao == 'TESTE'
    assert tipo_contrato.ativo is True

def test_nao_deve_criar_um_tipo_de_contrato_com_descricao_vazia():
    tipo_contrato = TipoContrato(1, '', True)
    assert tipo_contrato.valida_descricao() == 'Descrição é obrigatória'

def test_nao_deve_criar_um_tipo_de_contrato_com_descricao_maior_que_30_caracteres():
    tipo_contrato = TipoContrato(1, 'djfhfgdhfjkghfjdhfjghfjghfjghfj', True)
    assert tipo_contrato.valida_descricao() == 'Descrição só pode ter até 30 caracteres'

def test_deve_criar_um_tipo_de_contrato_para_um_json():
    tipo_contrato = TipoContrato(1, 'teste', True)
    json = tipo_contrato.toJson()
    assert json['id'] == 1
    assert json['descricao'] == 'TESTE'
    assert json['ativo'] is True