from datetime import datetime
from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar


def test_deve_criar_uma_contas_a_pagar_validada():
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste", 
                               valor=150.6, 
                               data_vencimento=datetime(2024, 5, 30), 
                               documento="", 
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               id_cliente=1,
                               desc_centro_custo="",
                               desc_plano_contas=""
                              )
    assert contas_pagar.validator() is None

def test_nao_deve_criar_uma_contas_a_pagar_com_descricao_vazia():
    contas_pagar = ContasPagar(id=1, 
                               descricao="", 
                               valor=150.6, 
                               data_vencimento=datetime(2024, 5, 30), 
                               documento="", 
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               desc_centro_custo="",
                               desc_plano_contas=""
                              )
    assert contas_pagar.validator() == "Descrição é obrigatória"

def test_nao_deve_criar_uma_contas_a_pagar_com_descricao_maior_que_50_caracteres():
    contas_pagar = ContasPagar(id=1, 
                               descricao="dlakjdlkajdlkajdlakjdlkajdlkajdlkjaldjaldjalksjdkld",
                               valor=150.6, 
                               data_vencimento=datetime(2024, 5, 30), 
                               documento="", 
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               desc_centro_custo="",
                               desc_plano_contas=""
                              )
    assert contas_pagar.validator() == "Descrição só pode ter até 50 caracteres"

def test_nao_deve_criar_uma_contas_a_pagar_com_valor_igual_zero():
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               valor=0, 
                               data_vencimento=datetime(2024, 5, 30), 
                               documento="", 
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               desc_centro_custo="",
                               desc_plano_contas=""
                              )
    assert contas_pagar.validator() == "Valor deve ser maior que zero"

def test_nao_deve_criar_uma_contas_a_pagar_com_documento_maior_que_50_caracteres():
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               valor=105, 
                               data_vencimento=datetime(2024, 5, 30),
                               documento="dkjaçdkjaçkdjçakjdçaksjdçakjsdçkajsçdlkjdjdkfkdjfkd",
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               desc_centro_custo="",
                               desc_plano_contas=""
                              )
    assert contas_pagar.validator() == "Documento só pode ter até 50 caracteres"

def test_nao_deve_criar_uma_contas_a_pagar_com_dados_pagamento_maior_que_700_caracteres():
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               valor=105, 
                               data_vencimento=datetime(2024, 5, 30),
                               documento="",
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               desc_centro_custo="",
                               desc_plano_contas="",
                               dados_pagamento="""djhaldjhaldjhlajdhlajshdljashdljashdljashdlajshdljashdljashdljashdljah
                                                  askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlk
                                                  askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlk
                                                  askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlk
                                                  askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlk
                                                  askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlk
                                                  askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlk
                                                  askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlk
                                                  askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlk
                                                  askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlkd"""
                              )
    assert contas_pagar.validator() == "Dados pagamento só pode ter até 700 caracteres"
    
def test_nao_deve_criar_uma_contas_a_pagar_com_obs_maior_que_700_caracteres():
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               valor=105, 
                               data_vencimento=datetime(2024, 5, 30),
                               documento="",
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               desc_centro_custo="",
                               desc_plano_contas="",
                               obs="""djhaldjhaldjhlajdhlajshdljashdljashdljashdlajshdljashdljashdljashdljah
                                      askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlk
                                      askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlk
                                      askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlk
                                      askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlk
                                      askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlk
                                      askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlk
                                      askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlk
                                      askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlk
                                      askdjlaskjdlakjsdlkajsdlkjasldkjalskjdlaskjdlaksjdlkasjdlkajsdlkasjdlkd"""
                              )
    assert contas_pagar.validator() == "Observação só pode ter até 700 caracteres"

def test_nao_deve_criar_uma_contas_a_pagar_com_parcela_maior_que_10_caracteres():
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               valor=105, 
                               data_vencimento=datetime(2024, 5, 30),
                               documento="",
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               desc_centro_custo="",
                               desc_plano_contas="",
                               parcela="djdkdjdkdjk"
                              )
    assert contas_pagar.validator() == "Parcela só pode ter até 10 caracteres"

def test_nao_deve_criar_uma_contas_a_pagar_com_descricao_parcela_maior_que_30_caracteres():
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               valor=105, 
                               data_vencimento=datetime(2024, 5, 30),
                               documento="",
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               desc_centro_custo="",
                               desc_plano_contas="",
                               descricao_parcela="djdkdjdkdjksdjsldkjdlsjdddfrotf"
                              )
    assert contas_pagar.validator() == "Descrição parcela só pode ter até 30 caracteres"

def test_nao_deve_criar_uma_contas_a_pagar_com_dois_favorecidos():
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               valor=105, 
                               data_vencimento=datetime(2024, 5, 30),
                               documento="",
                               id_centro_custo=1,
                               id_plano_contas=1,
                               desc_centro_custo="",
                               desc_plano_contas="",
                               id_cliente=1,
                               id_colaborador=1
                              )
    assert contas_pagar.validator() == "Somente um favorecido é permitido"

def test_deve_criar_uma_contas_a_pagar_para_um_json_somente_com_parametros_obrigatorios():
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               valor=105, 
                               data_vencimento=datetime(2024, 5, 30),
                               documento="",
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               desc_centro_custo="",
                               desc_plano_contas="",
                              )
    json = contas_pagar.toJson()
    assert json["id"] == 1
    assert json["descricao"] == "TESTE"
    assert json["valor"] == 105
    assert json["data_vencimento"] == "2024-05-30T00:00:00"
    assert json["documento"] == ""
    assert json["id_centro_custo"] == 1
    assert json["id_plano_contas"] == 1
    assert json["desc_centro_custo"] == ""
    assert json["desc_plano_contas"] == ""
    assert json["id_cliente"] is None
    assert json["desc_cliente"] is None
    assert json["id_colaborador"] is None
    assert json["desc_colaborador"] is None
    assert json["dados_pagamento"] is None
    assert json["obs"] is None
    assert json["id_status"] is None
    assert json["desc_status"] is None
    assert json["data_cadastro"] is None
    assert json["usuario_cadastro"] is None
    assert json["aprovado"] is False
    assert json["data_aprovado"] is None
    assert json["usuario_aprovado"] is None
    assert json["data_pagamento"] is None
    assert json["valor_pagamento"] is None
    assert json["id_conta_bancaria"] is None
    assert json["desc_conta_bancaria"] is None
    assert json["usuario_baixa"] is None
    assert json["parcela"] is None
    assert json["descricao_parcela"] is None
    assert json["id_guia_fiscal"] is None
    assert json["id_filial"] is None
    assert json["desc_filial"] is None
    assert json["id_faturamento_coligada"] is None

def test_deve_criar_uma_contas_a_pagar_para_um_json_com_todos_parametros():
    contas_pagar = ContasPagar(id=1, 
                               descricao="teste",
                               valor=105.50, 
                               data_vencimento=datetime(2024, 5, 30),
                               documento="",
                               id_centro_custo=1, 
                               id_plano_contas=1,
                               desc_centro_custo="",
                               desc_plano_contas="",
                               id_cliente=1,
                               desc_cliente="",
                               id_colaborador=1,
                               desc_colaborador="",
                               dados_pagamento="",
                               obs="",
                               id_status=1,
                               desc_status="",
                               data_cadastro=datetime(2024, 4, 30),
                               usuario_cadastro="",
                               aprovado=False,
                               data_aprovado=datetime(2024, 4, 30),
                               usuario_aprovado="",
                               data_pagamento=datetime(2024, 4, 30),
                               valor_pagamento=105.50,
                               id_conta_bancaria=1,
                               desc_conta_bancaria="",
                               usuario_baixa="",
                               parcela="",
                               descricao_parcela="",
                               id_guia_fiscal=1,
                               id_filial=1,
                               desc_filial="",
                               id_faturamento_coligada=1
                              )
    json = contas_pagar.toJson()
    assert json["id"] == 1
    assert json["descricao"] == "TESTE"
    assert json["valor"] == 105.50
    assert json["data_vencimento"] == "2024-05-30T00:00:00"
    assert json["documento"] == ""
    assert json["id_centro_custo"] == 1
    assert json["id_plano_contas"] == 1
    assert json["desc_centro_custo"] == ""
    assert json["desc_plano_contas"] == ""
    assert json["id_cliente"] == 1
    assert json["desc_cliente"] == ""
    assert json["id_colaborador"] == 1
    assert json["desc_colaborador"] == ""
    assert json["dados_pagamento"] == ""
    assert json["obs"]  == ""
    assert json["id_status"] == 1
    assert json["desc_status"] == ""
    assert json["data_cadastro"] == "2024-04-30T00:00:00"
    assert json["usuario_cadastro"] == ""
    assert json["aprovado"] is False
    assert json["data_aprovado"] == "2024-04-30T00:00:00"
    assert json["usuario_aprovado"] == ""
    assert json["data_pagamento"] == "2024-04-30T00:00:00"
    assert json["valor_pagamento"] == 105.50
    assert json["id_conta_bancaria"] == 1
    assert json["desc_conta_bancaria"] == ""
    assert json["usuario_baixa"] == ""
    assert json["parcela"] == ""
    assert json["descricao_parcela"] == ""
    assert json["id_guia_fiscal"] == 1
    assert json["id_filial"] == 1
    assert json["desc_filial"] == ""
    assert json["id_faturamento_coligada"] == 1

def test_deve_criar_uma_contas_pagar_de_um_json_valido_somente_com_parametros_obrigatorios():
    json = {
        "id": 1,
        "descricao": "TESTE",
        "valor": 105.50,
        "data_vencimento": "2024-05-30T00:00:00",
        "documento": "doctest-001",
        "id_centro_custo": 1,
        "id_plano_contas": 1,
        "id_cliente": None,
        "id_colaborador": None,
        "dados_pagamento": None,
        "obs": None,
        "id_status": None,
        "data_cadastro": None,
        "usuario_cadastro": None,
        "aprovado": None,
        "data_aprovado": None,
        "usuario_aprovado": None,
        "data_pagamento": None,
        "valor_pagamento": None,
        "id_conta_bancaria": None,
        "usuario_baixa": None,
        "parcela": None,
        "descricao_parcela": None,
        "id_guia_fiscal": None,
        "id_filial": None,
        "id_faturamento_coligada": None,
    }
    contas_pagar = ContasPagar.fromJson(json)
    assert contas_pagar is not None
    assert contas_pagar.id == 1
    assert contas_pagar.descricao == "TESTE"
    assert contas_pagar.valor == 105.5
    assert contas_pagar.data_vencimento == datetime(2024, 5, 30)
    assert contas_pagar.documento == "DOCTEST-001"
    assert contas_pagar.id_centro_custo == 1
    assert contas_pagar.id_plano_contas == 1

def test_deve_criar_uma_contas_pagar_de_um_json_valido_com_todos_parametros_():
    json = {
        "id": 1,
        "descricao": "TESTE",
        "valor": 105.50,
        "data_vencimento": "2024-05-30T00:00:00",
        "documento": "doctest-001",
        "id_centro_custo": 1,
        "id_plano_contas": 1,
        "id_cliente": 1,
        "id_colaborador": 1,
        "dados_pagamento": "teste",
        "obs": "teste",
        "id_status": 1,
        "data_cadastro": "2024-05-30T00:00:00",
        "usuario_cadastro": "SISTEMA",
        "aprovado": False,
        "data_aprovado": "2024-05-30T00:00:00",
        "usuario_aprovado": "SISTEMA",
        "data_pagamento": "2024-05-30T00:00:00",
        "valor_pagamento": 105.5,
        "id_conta_bancaria": 1,
        "usuario_baixa": "SISTEMA",
        "parcela": "1/1",
        "descricao_parcela": "teste",
        "id_guia_fiscal": 1,
        "id_filial": 1,
        "id_faturamento_coligada": 1,
    }
    contas_pagar = ContasPagar.fromJson(json)
    assert contas_pagar is not None
    assert contas_pagar.id == 1
    assert contas_pagar.descricao == "TESTE"
    assert contas_pagar.valor == 105.5
    assert contas_pagar.data_vencimento == datetime(2024, 5, 30)
    assert contas_pagar.documento == "DOCTEST-001"
    assert contas_pagar.id_centro_custo == 1
    assert contas_pagar.id_plano_contas == 1
    assert contas_pagar.id_cliente == 1
    assert contas_pagar.id_colaborador == 1
    assert contas_pagar.dados_pagamento == "teste"
    assert contas_pagar.obs == "teste"
    assert contas_pagar.id_status == 1
    assert contas_pagar.data_cadastro == datetime(2024, 5, 30)
    assert contas_pagar.usuario_cadastro == "SISTEMA"
    assert contas_pagar.aprovado == False
    assert contas_pagar.data_aprovado == datetime(2024, 5, 30)
    assert contas_pagar.usuario_aprovado == "SISTEMA"
    assert contas_pagar.data_pagamento == datetime(2024, 5, 30)
    assert contas_pagar.valor_pagamento == 105.5
    assert contas_pagar.id_conta_bancaria == 1
    assert contas_pagar.usuario_baixa == "SISTEMA"
    assert contas_pagar.parcela == "1/1"
    assert contas_pagar.descricao_parcela == "teste"
    assert contas_pagar.id_guia_fiscal == 1
    assert contas_pagar.id_filial == 1
    assert contas_pagar.id_faturamento_coligada == 1

def test_nao_deve_criar_uma_contas_pagar_de_um_json_invalido():
    json = {}
    contas_pagar = ContasPagar.fromJson(json)
    assert contas_pagar is None
