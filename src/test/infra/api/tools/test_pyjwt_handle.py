from datetime import timedelta
from src.domain.assets.assets import get_data_atual
from src.infra.api.tools.pyjwt_handle import PyJWTHandle
from src.infra.api.tools.jwt_generator import JWTGenerator
from src.domain.assets.environ_variables import EnvironVariables

env_var = EnvironVariables()


def test_deve_criar_um_jwt():
    jwt = PyJWTHandle()
    date_now = get_data_atual()
    date_exp = date_now + timedelta(minutes=120)
    payload = {
        "iss": "https:matriz.autlog.com.br",
        "aud": "Autlog ERP",
        "iat": date_now.timestamp(),
        "exp": date_exp.timestamp(),
        "sub": "usuario.teste"
    }
    access_token = jwt.encode(payload, "my_secret", "HS256")
    print(access_token)
    assert len(access_token) > 0


def test_deve_decodificar_um_jwt():
    jwt = PyJWTHandle()
    encoded_jwt = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJodHRwczptYXRyaXouYXV0bG9nLmNvbS5iciIsImF1ZCI6IkF1dGxvZyBFUlAiLCJpYXQiOjE2ODUwMjM1OTguNDY0NDI5LCJleHAiOjE2ODUwMjM2NTguNDY0NDI5LCJzdWIiOiJ1c3VhcmlvLnRlc3RlIn0.IoZkrbH2zuio93qcIDGK_0hx1Zldx3b9wuu5_a14mBM"
    options = {
        "audience": "Autlog ERP",
        "verify_exp": None
    }
    decoded_jwt = jwt.decode(encoded_jwt, "my_secret", "HS256", options)
    assert decoded_jwt is not None
    assert decoded_jwt["iss"] == "https:matriz.autlog.com.br"
    assert decoded_jwt["aud"] == "Autlog ERP"
    assert decoded_jwt["sub"] == "usuario.teste"


def test_deve_validar_um_jwt_com_criptografia_privada():
    jwt = PyJWTHandle()
    date_now = get_data_atual()
    date_exp = date_now + timedelta(minutes=120)
    private_key = env_var.private_key
    public_key = env_var.public_key

    payload = {
        "iss": "https:matriz.autlog.com.br",
        "aud": "Autlog ERP",
        "iat": date_now.timestamp(),
        "exp": date_exp.timestamp(),
        "sub": "usuario.teste"
    }
    encoded_jwt = jwt.encode(payload, private_key, "RS256")
    decoded_jwt = jwt.decode(encoded_jwt, public_key, "RS256", options={"audience": "Autlog ERP"})
    assert decoded_jwt is not None
    assert decoded_jwt["iss"] == "https:matriz.autlog.com.br"
    assert decoded_jwt["aud"] == "Autlog ERP"
    assert decoded_jwt["sub"] == "usuario.teste"


def test_deve_validar_um_jwt_com_criptografia_privada_usando_jwt_generator():
    jwt = PyJWTHandle()
    jwt_generator = JWTGenerator(jwt)
    access_token = jwt_generator.create_access_token("SISTEMA")
    refresh_token = jwt_generator.create_refresh_token("SISTEMA")
    decoded_refresh_token = jwt.decode(refresh_token, env_var.public_key, env_var.crypto_algorithm, options={"audience": env_var.audience})
    decoded_access_token = jwt.decode(access_token, env_var.public_key, env_var.crypto_algorithm, options={"audience": env_var.audience})
    assert decoded_access_token is not None
    assert decoded_refresh_token is not None
    assert decoded_access_token.get("sub") == "SISTEMA"
    assert decoded_access_token.get("refresh") is None
    assert decoded_refresh_token.get("sub") == "SISTEMA"
    assert decoded_refresh_token.get("refresh") is True
