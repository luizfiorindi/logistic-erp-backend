import pytest
from src.infra.api.http.requests_http_service import RequestsHttpService

BASE_URL = "http://localhost:5000"

@pytest.fixture(scope='module')
def inicial():
    try:
        http_service = RequestsHttpService()
        http_service.get(BASE_URL, None)
    except Exception:
        pytest.skip('Depende de conexão de rede e API', allow_module_level=True)

def test_deve_consultar_cep(inicial):
    http_service = RequestsHttpService()
    payload = {'cep':'06460010'}
    res = http_service.get(BASE_URL,payload)
    assert res.status_code == 200

def test_deve_consultar_cep_correios(inicial):
    URL_CORREIOS = "https://api.correios.com.br/cep/v1/enderecos/06460010"
    http_service = RequestsHttpService()
    res = http_service.get(URL_CORREIOS,None)
    assert res.status_code == 200

#def test_deve_adicionar_cep(inicial):

#def test_deve_alterar_cep(inicial):

def test_deve_excluir_cep(inicial):

