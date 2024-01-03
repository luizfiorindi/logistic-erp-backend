from src.domain.clientes.cep_dto import CepDTO
from src.domain.clientes.cep import Cep


class CepController:
    def __init__(self, cep_dto: CepDTO) -> None:
        self.cep_dto = cep_dto


# def busca_cep(self, cep: str) -> list[Cep]:
#    self.cep = cep
#    self.cep =
    # return list[Cep]
#    return []
# def consulta_cliente(self, ) -> dict:
#     self.cep = cep
