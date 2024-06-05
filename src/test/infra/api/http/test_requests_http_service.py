import pytest
from src.infra.api.http.requests_http_service import RequestsHttpService

BASE_URL = "http://localhost:5000"
LOGIN_URL = BASE_URL + "/login"


@pytest.fixture(scope='module')
def inicial():
    try:
        http_service = RequestsHttpService()
        http_service.get(BASE_URL, None)
    except Exception:
        pytest.skip('Depende de conexão de rede e API', allow_module_level=True)


def test_deve_executar_o_metodo_post(inicial):
    payload = {"id_usuario": "SISTEMA", "senha": "@Autlog124"}
    http_service = RequestsHttpService()
    res = http_service.post(url=LOGIN_URL, data=payload, header=None)
    assert res.status_code == 200 or res.status_code == 401


def test_deve_executar_o_metodo_get(inicial):
    http_service = RequestsHttpService()
    http_service.get(BASE_URL, None)
    assert True
