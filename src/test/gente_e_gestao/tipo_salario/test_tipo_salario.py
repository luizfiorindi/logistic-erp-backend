from src.domain.gente_e_gestao.tipo_salario.tipo_salario import TipoSalario


def test_deve_criar_um_tipo_salario_validado():
    tipo_salario = TipoSalario(1, "teste", True)
    assert tipo_salario.valida_descricao() is None
    assert tipo_salario.id == 1
    assert tipo_salario.descricao == "TESTE"
    assert tipo_salario.ativo is True

def test_nao_deve_criar_um_tipo_salario_com_descricao_vazia():
    tipo_salario = TipoSalario(1, "", True)
    assert tipo_salario.valida_descricao() == "Descrição é obrigatória"

def test_nao_deve_criar_um_tipo_salario_com_descricao_maior_que_30_caracteres():
    tipo_salario = TipoSalario(1, "fjdkfjdhfhdjfhdjfhdjfhdjfhdjfhj", True)
    assert tipo_salario.valida_descricao() == "Descrição só pode ter até 30 caracteres"

def test_deve_criar_um_tipo_salario_para_json():
    tipo_salario = TipoSalario(1, "teste", True)
    json = tipo_salario.to_json()
    assert json["id"] == 1
    assert json["descricao"] == "TESTE"
    assert json["ativo"] == True
