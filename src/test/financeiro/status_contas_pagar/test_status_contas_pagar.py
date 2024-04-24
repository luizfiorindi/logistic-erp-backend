from src.domain.financeiro.status_contas_pagar.status_contas_pagar import StatusContasPagar


def test_deve_criar_um_status_contas_pagar_validado():
    status_cp = StatusContasPagar(1, "teste", True)
    assert status_cp.valida_descricao() is None
    assert status_cp.id == 1
    assert status_cp.descricao == "TESTE"
    assert status_cp.ativo is True

def test_nao_deve_criar_um_status_contas_pagar_com_descricao_vazia():
    status_cp = StatusContasPagar(1, "", True)
    assert status_cp.valida_descricao() == "Descrição é obrigatória"

def test_nao_deve_criar_um_status_contas_pagar_com_descricao_maior_que_50_caracteres():
    status_cp = StatusContasPagar(1, "fsdfjslfjslfjsljfskljflskjflskjflksdjflsdjfksjfsjfsjfksjsjfksjfk", True)
    assert status_cp.valida_descricao() == "Descrição só pode ter até 50 caracteres"

def test_deve_criar_um_status_contas_pagar_de_um_json():
    json = {"id": 1, "descricao": "teste", "ativo": True}
    status_cp = StatusContasPagar.fromJson(json)
    assert status_cp is not None
    assert status_cp.id == 1
    assert status_cp.descricao == "TESTE"
    assert status_cp.ativo == True

def test_nao_deve_criar_um_status_contas_pagar_de_um_json_invalido():
    json = {"id": "", "descricao": "teste", "ativo": True}
    status_cp = StatusContasPagar.fromJson(json)
    assert status_cp is None

def test_deve_criar_um_status_contas_pagar_vazio_de_um_json_invalido():
    json = {}
    status_cp = StatusContasPagar.fromJson(json)
    assert isinstance(status_cp, StatusContasPagar)
    assert status_cp.id == -1
    assert status_cp.descricao == ""
    assert status_cp.ativo == True

def test_deve_criar_um_status_contas_pagar_para_um_json():
    status_cp = StatusContasPagar(1, "teste", True)
    json = status_cp.toJson()
    assert json["id"] == 1
    assert json["descricao"] == "TESTE"
    assert json["ativo"] == True
