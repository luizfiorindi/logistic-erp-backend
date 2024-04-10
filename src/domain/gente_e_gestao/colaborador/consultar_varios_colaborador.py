from typing import TypedDict

from src.domain.gente_e_gestao.colaborador.colaborador import Colaborador
from src.domain.gente_e_gestao.colaborador.colaborador_repository import ColaboradorRepository

ConsultarColaboradorFiltros = TypedDict("ConsultarColaboradorFiltros", {
    "nome": str | None,
    "cpf": str | None,
    "id_status": int | None,
})

class ConsultarVariosColaborador:
    def __init__(self, repository:ColaboradorRepository) -> None:
        self.__repository = repository

    def execute(self, filtros:ConsultarColaboradorFiltros) -> list[Colaborador] | str:
        output = self.__repository.consultar_varios(cpf=filtros["cpf"], nome=filtros["nome"], id_status=filtros["id_status"])
        if output is None:
            return "Nenhum colaborador encontrato"
        return output