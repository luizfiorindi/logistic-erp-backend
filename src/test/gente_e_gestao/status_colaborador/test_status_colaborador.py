from src.domain.gente_e_gestao.status_colaborador.status_colaborador import StatusColaborador


def test_deve_criar_um_status_colaborador_validado():
    status_colaborador = StatusColaborador(1, "teste", True, True)
    assert status_colaborador.valida_descricao() is None
    assert status_colaborador.id == 1
    assert status_colaborador.descricao == "TESTE"
    assert status_colaborador.ativo is True    
    assert status_colaborador.recebe_salario is True

def test_nao_deve_criar_um_status_colaborador_com_descricao_vazia():
    status_colaborador = StatusColaborador(1, "", True, True)
    assert status_colaborador.valida_descricao() == "Descrição é obrigatória"

def test_nao_deve_criar_um_status_colaborador_com_descricao_maior_que_30_caracteres():
    status_colaborador = StatusColaborador(1, "fkfjdkfjdkfjdkfjdkfjdkfjdkfjdkfjd", True, True)
    assert status_colaborador.valida_descricao() == "Descrição só pode ter até 30 caracteres"

def test_deve_criar_um_status_colaborador_para_um_json():
    status_colaborador = StatusColaborador(1, "teste", True, True)
    json = status_colaborador.to_json()
    assert json['id'] == 1
    assert json['descricao'] == 'TESTE'
    assert json['ativo'] is True
    assert json['recebe_salario'] is True