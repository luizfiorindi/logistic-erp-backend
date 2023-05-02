from src.domain.usuarios.perfil_acessos import PerfilAcesso

acessos = {
    "cMENU_RECEBIMENTO_PA": True,
    "cMENU_CADASTRO_PA": True,
    "cMENU_FERRAMENTAS_PA": True,
    "cMENU_INVENTARIO_PA": True,
    "cMENU_EXPEDICAO_PA": True,
    "cMENU_OS_PA": True,
    "cTI_PA": True
}

def test_deve_criar_um_novo_perfil():
    perfil_teste = PerfilAcesso(None, "PERFIL TESTE", True, acessos)
    assert isinstance(perfil_teste, PerfilAcesso)

def test_deve_criar_um_novo_perfil_e_consultar_suas_propriedades():
    perfil_teste = PerfilAcesso(1, "PERFIL TESTE", True, acessos)
    assert perfil_teste.nome == "PERFIL TESTE"
    assert perfil_teste.ativo == True
    assert perfil_teste.acessos["cTI_PA"] == True
    assert perfil_teste.id == 1