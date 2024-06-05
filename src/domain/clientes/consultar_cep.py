from src.domain.clientes.cep_repository import CepRepository
from src.domain.clientes.cep import Cep


class ConsultarCep:
    def __init__(self, cep_repository: CepRepository) -> None:
        self.cep_repository = cep_repository

    def executar(self, cep: str) -> Cep | None:
        self.cep = cep
        dados_cep = self.cep_repository.consultar_cep(cep)
        return dados_cep
