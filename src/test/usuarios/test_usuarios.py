from src.domain.usuarios.usuarios import Usuario



def test_deve_criar_um_usuario():
    usuario_teste = Usuario("usuario.teste","Usuario Teste","usuario.teste@teste.com.br","12345")
    assert usuario_teste.get_id == "usuario.teste"


