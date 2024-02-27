from src.domain.gente_e_gestao.status_colaborador.status_colaborador_repository import StatusColaboradorRepository


class ExcluirStatusColaborador:
    def __init__(self, repository:StatusColaboradorRepository) -> None:
        self.__repository = repository
    
    def execute(self, id:int) -> bool | str:
        cons_status = self.__repository.consultar(id)
        if cons_status is None:
            return "Status colaborador não cadastrado"
        output = self.__repository.excluir(id)
        if not output:
            return "Erro ao excluir status colaborador"
        return output