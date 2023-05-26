from src.infra.api.tools.jwt_generator import JWTGenerator
from src.infra.api.tools.pyjwt_handle import PyJWTHandle


def test_deve_criar_um_access_token():
    jwt = PyJWTHandle()
    jwt_generator = JWTGenerator(jwt)
    access_token = jwt_generator.create_access_token("sub_teste")
    assert len(access_token) > 0

def test_deve_criar_um_refresh_token():
    jwt = PyJWTHandle()
    jwt_generator = JWTGenerator(jwt)
    refresh_token = jwt_generator.create_refresh_token("sub_teste")
    assert len(refresh_token) > 0

