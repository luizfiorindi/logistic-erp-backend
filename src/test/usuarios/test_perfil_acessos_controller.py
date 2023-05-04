from src.domain.usuarios.perfil_acessos import PerfilAcesso
from src.domain.usuarios.perfil_acessos_controller import PerfilAcessoController
from src.domain.usuarios.perfil_acessos_dto_memory import PerfilAcessoDTOMemory


acessos = {
    "cMENU_RECEBIMENTO_PA": True,
    "cMENU_CADASTRO_PA": True,
    "cMENU_FERRAMENTAS_PA": True,
    "cMENU_INVENTARIO_PA": True,
    "cMENU_EXPEDICAO_PA": True,
    "cMENU_OS_PA": True,
    "cTI_PA": True
}

def test_deve_salvar_um_novo_perfil():
    perfil_teste = PerfilAcesso("Perfil Teste", acessos)
    perfil_acesso_dto_memory = PerfilAcessoDTOMemory([])
    perfil_acesso_controller = PerfilAcessoController(perfil_acesso_dto_memory)
    assert perfil_acesso_controller.salvar(perfil_teste) == True

def test_deve_consultar_um_perfil():
    perfil_teste = PerfilAcesso("Perfil Teste", acessos, 1)
    perfil_acesso_dto_memory = PerfilAcessoDTOMemory([])
    perfil_acesso_controller = PerfilAcessoController(perfil_acesso_dto_memory)
    perfil_acesso_controller.salvar(perfil_teste) == True
    perfil_consulta = perfil_acesso_controller.consultar(1)
    assert perfil_consulta is not None
    assert perfil_consulta.nome == "Perfil Teste"

def test_deve_consultar_mais_de_um_perfil():
    perfil_teste = PerfilAcesso("Perfil Teste", acessos, 1)
    perfil_teste2 = PerfilAcesso("Perfil Teste2", acessos, 2)
    perfil_teste3 = PerfilAcesso("Perfil Teste3", acessos, 3)
    perfil_acesso_dto_memory = PerfilAcessoDTOMemory([perfil_teste, perfil_teste2])
    perfil_acesso_controller = PerfilAcessoController(perfil_acesso_dto_memory)
    lista_perfil = perfil_acesso_controller.consultar_todos()
    assert lista_perfil is not None
    assert lista_perfil.count(perfil_teste) == 1
    assert lista_perfil.count(perfil_teste2) == 1
    assert lista_perfil.count(perfil_teste3) == 0

def test_nao_deve_consultar_mais_de_um_pefil():
    perfil_acesso_dto_memory = PerfilAcessoDTOMemory([])
    perfil_acesso_controller = PerfilAcessoController(perfil_acesso_dto_memory)
    assert perfil_acesso_controller.consultar_todos() == None

def test_deve_alterar_um_perfil():
    perfil_teste = PerfilAcesso("Perfil Teste", acessos, 1)
    perfil_teste2 = PerfilAcesso("Perfil Teste2", acessos, 2)
    perfil_teste3 = PerfilAcesso("Perfil Teste3", acessos, 3)
    perfil_acesso_dto_memory = PerfilAcessoDTOMemory([perfil_teste, perfil_teste2, perfil_teste3])
    perfil_acesso_controller = PerfilAcessoController(perfil_acesso_dto_memory)
    perfil_teste2.nome = "Perfil Teste2Alterado"
    perfil_teste2.ativo = False
    perfil_teste2.acessos["cMENU_RECEBIMENTO_PA"] = False
    assert perfil_acesso_controller.alterar(perfil_teste2) == True
    perfil_alterado = perfil_acesso_controller.consultar(2)
    assert perfil_alterado.nome == "Perfil Teste2Alterado"
    assert perfil_alterado.ativo == False
    assert perfil_alterado.acessos["cMENU_RECEBIMENTO_PA"] == False

def test_nao_deve_alterar_um_perfil_inexistente():
    perfil_teste = PerfilAcesso("Perfil Teste", acessos, 1)
    perfil_teste2 = PerfilAcesso("Perfil Teste2", acessos, 2)
    perfil_teste3 = PerfilAcesso("Perfil Teste3", acessos, 3)
    perfil_acesso_dto_memory = PerfilAcessoDTOMemory([perfil_teste, perfil_teste2])
    perfil_acesso_controller = PerfilAcessoController(perfil_acesso_dto_memory)
    assert perfil_acesso_controller.alterar(perfil_teste3) == "Perfil não econtrado"