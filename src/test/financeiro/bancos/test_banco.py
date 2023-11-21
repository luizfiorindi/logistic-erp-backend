from src.domain.financeiro.bancos.banco import Banco


def test_deve_criar_um_banco_e_validar_nome():
    banco = Banco(000, "Novo Banco", True)
    assert banco.valida_nome() is None

def test_nao_deve_validar_nome_vazio():
    banco = Banco(000, "", True)
    assert isinstance(banco.valida_nome(), str)

def test_nao_deve_validar_nome_com_mais_de_100_caracteres():
    nome = "Nome com mais de 100 caracteres fkfjghdfurhfurhffjrjhfurufhrufurhfjrufhrufkrirhfururufhrjrufurhfjrufjrhfurjf"
    banco = Banco(000, nome, True)
    assert isinstance(banco.valida_nome(), str)
