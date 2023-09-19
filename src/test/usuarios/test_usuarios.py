from src.domain.usuarios.usuarios import Usuario


def test_deve_criar_um_usuario():
    usuario_teste = Usuario("usuario.teste", "Usuario Teste", "usuario.teste@teste.com.br", "12345")
    assert usuario_teste.id == "USUARIO.TESTE"


def test_deve_criar_um_usuario_e_alterar_suas_propriedades():
    usuario_teste = Usuario("usuario.teste", "Usuario Teste", "usuario.teste@teste.com.br", "12345")
    usuario_teste.altera_senha = False
    usuario_teste.ativo = False
    usuario_teste.email = "usuario.teste@teste.com"
    usuario_teste.nome = "Usuario Teste2"
    usuario_teste.ponto_padrao = 2
    usuario_teste.senha = "54321"
    assert usuario_teste.altera_senha is False
    assert usuario_teste.ativo is False
    assert usuario_teste.email == "usuario.teste@teste.com"
    assert usuario_teste.nome == "Usuario Teste2"
    assert usuario_teste.ponto_padrao == 2
    assert usuario_teste.senha == "54321"
