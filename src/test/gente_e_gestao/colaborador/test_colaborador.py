from src.domain.gente_e_gestao.colaborador.colaborador import Colaborador
from datetime import date

def test_deve_criar_um_colaborador_validado():
    colaborador = Colaborador(id=1,
                              nome="Teste de Teste", 
                              cpf="774.092.710-43",
                              rg="12345",
                              id_genero=1,
                              data_nascimento=date(1980, 1, 1),
                              id_status=1,
                              id_departamento=1,
                              id_tipo_salario=1,
                              agencia=123,
                              digito_agencia=1,
                              conta=1234,
                              digito_conta=1,
                              id_tipo_conta=1,
                              id_banco=1,
                              adiantamento=True,
                              id_tipo_contrato=1,
                              conta_pj=True,
                              cnpj_pj="24.570.694/0001-60",
                              data_ini_ferias=date(2024, 10, 1),
                              data_fim_ferias=date(2024, 10, 15),
                             )
    assert colaborador.validator() is None
    assert colaborador.nome == "TESTE DE TESTE"
    assert colaborador.cpf == "77409271043"
    assert colaborador.rg == "12345"
    assert colaborador.id_genero == 1
    assert colaborador.data_nascimento == date(1980, 1, 1)
    assert colaborador.id_status == 1
    assert colaborador.id_departamento == 1
    assert colaborador.id_tipo_salario == 1
    assert colaborador.agencia == 123
    assert colaborador.digito_agencia == 1
    assert colaborador.conta == 1234
    assert colaborador.digito_conta == 1
    assert colaborador.id_tipo_conta == 1
    assert colaborador.id_banco == 1
    assert colaborador.adiantamento is True
    assert colaborador.id_tipo_contrato == 1
    assert colaborador.conta_pj is True
    assert colaborador.cnpj_pj == "24570694000160"
    assert colaborador.data_ini_ferias == date(2024, 10, 1)
    assert colaborador.data_fim_ferias == date(2024, 10, 15)

def test_nao_deve_criar_um_colaborador_com_nome_vazio():
    colaborador = Colaborador()
    assert colaborador.validator() == "Nome é obrigatório"

def test_nao_deve_criar_um_colaborador_com_nome_maior_que_100_caracteres():
    colaborador = Colaborador(nome="kdjasldkjaslkdjaslkdjaslkdjaslkdjaslkdjalskdjaslkdjaslkdjlaskjdlaskjdlaskjdlaskjdasdkkdaskdjlaksjdlkajsdlkjasdlkajsdlkajdlaksjdlaksjd")
    assert colaborador.validator() == "Nome só pode ter até 100 caracteres"

def test_nao_deve_criar_um_colaborador_com_cpf_vazio():
    colaborador = Colaborador(nome="teste de teste")
    assert colaborador.validator() == "CPF é obrigatório"

def test_nao_deve_criar_um_colaborador_com_cpf_invalido():
    colaborador = Colaborador(nome="teste de teste", cpf="001.001.101-01")
    assert colaborador.validator() == "CPF inválido"

def test_nao_deve_criar_um_colaborador_com_rg_maior_que_18_caracteres():
    colaborador = Colaborador(nome="teste de teste", cpf="774.092.710-43", rg="45654d5d65456545655")
    assert colaborador.validator() == "RG só pode ter até 18 caracteres"

def test_nao_deve_criar_um_colaborador_com_cnpj_invalido():
    colaborador = Colaborador(nome="teste de teste", cpf="774.092.710-43", conta_pj=True, cnpj_pj="01.010.011/0000-01")
    assert colaborador.validator() == "CNPJ PJ inválido"

def test_nao_deve_criar_um_colaborador_com_chave_pix_maior_que_100_caracteres():
    chave_pix = "dkfkdjfkdjfkdjfkdjfkdjfkdjfkdjfkdjfkdjfkdjfkdjfkdjfkdjfkdjfkdjfkdjfkddkdsjdjsjjdhjsdjsjsjsjdjddddsjsjj"
    colaborador = Colaborador(nome="teste de teste", cpf="774.092.710-43", chave_pix=chave_pix)
    assert colaborador.validator() == "Chave Pix só pode ter até 100 caracteres"

def test_deve_criar_um_colaborador_de_um_json():
    json = {
        "id": 1,
        "nome":"teste de teste",
        "cpf": "77409271043",
        "rg": "1234",
        "id_genero": 1,
        "data_nascimento": "1980-01-01",
        "id_status": 1,
        "id_departamento": 1,
        "id_tipo_salario": 1,
        "agencia": 123,
        "digito_agencia": 1,
        "conta": 1234,
        "digito_conta": 1,
        "id_tipo_conta": 1,
        "id_banco": 1,
        "adiantamento": False,
        "id_tipo_contrato": 1,
        "conta_pj": True,
        "cnpj_pj": "24570694000160",
        "data_ini_ferias" : "2024-10-01",
        "data_fim_ferias": "2024-10-15",
    }
    colaborador = Colaborador.fromJson(json)
    assert isinstance(colaborador, Colaborador)

def test_nao_deve_criar_um_colaborador_de_um_json_com_data_nascimento_invalida():
    json = {"data_nascimento": "1231354"}
    colaborador = Colaborador.fromJson(json)
    assert colaborador is None

def test_nao_deve_criar_um_colaborador_de_um_json_com_data_ini_ferias_invalida():
    json = {"data_ini_ferias": "1231354"}
    colaborador = Colaborador.fromJson(json)
    assert colaborador is None

def test_nao_deve_criar_um_colaborador_de_um_json_com_data_fim_ferias_invalida():
    json = {"data_fim_ferias": "1231354"}
    colaborador = Colaborador.fromJson(json)
    assert colaborador is None

def test_deve_criar_um_colaborador_para_um_json():
    colaborador = Colaborador(id=1,
                              nome="Teste de Teste", 
                              cpf="774.092.710-43",
                              rg="12345",
                              id_genero=1,
                              data_nascimento=date(1980, 1, 1),
                              id_status=1,
                              id_departamento=1,
                              id_tipo_salario=1,
                              agencia=123,
                              digito_agencia=1,
                              conta=1234,
                              digito_conta=1,
                              id_tipo_conta=1,
                              id_banco=1,
                              adiantamento=True,
                              id_tipo_contrato=1,
                              conta_pj=True,
                              cnpj_pj="24.570.694/0001-60",
                              data_ini_ferias=date(2024, 10, 1),
                              data_fim_ferias=date(2024, 10, 15),
                             )
    json = colaborador.toJson()
    assert isinstance(json, dict)
    assert json["id"] == 1
    assert json["nome"] == "TESTE DE TESTE"
    assert json["cpf"] == "77409271043"
    assert json["rg"] == "12345"
    assert json["id_genero"] == 1
    assert json["data_nascimento"] == "1980-01-01"
    assert json["id_status"] == 1
    assert json["id_departamento"] == 1
    assert json["id_tipo_salario"] == 1
    assert json["agencia"] == 123
    assert json["digito_agencia"] == 1
    assert json["conta"] == 1234
    assert json["digito_conta"] == 1
    assert json["id_tipo_conta"] == 1
    assert json["id_banco"] == 1
    assert json["adiantamento"] is True
    assert json["id_tipo_contrato"] == 1
    assert json["conta_pj"] is True
    assert json["cnpj_pj"] == "24570694000160"
    assert json["data_ini_ferias"] == "2024-10-01"
    assert json["data_fim_ferias"] == "2024-10-15"

def test_deve_criar_um_colaborador_vazio_para_um_json():
    colaborador = Colaborador()
    json = colaborador.toJson()
    assert isinstance(json, dict)