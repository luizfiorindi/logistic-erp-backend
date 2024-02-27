from src.domain.gente_e_gestao.status_colaborador.status_colaborador import StatusColaborador
from src.domain.gente_e_gestao.status_colaborador.status_colaborador_repository import StatusColaboradorRepository


class SalvarStatusColaborador:
    def __init__(self, repository:StatusColaboradorRepository) -> None:
        self.__repository = repository
    
    def execute(self, status_colaborador:StatusColaborador, id_usuario:str) -> bool | str:
        validado = status_colaborador.valida_descricao()
        if validado is not None:
            return validado
        output = self.__repository.salvar(status_colaborador, id_usuario)
        if not output:
            return "Erro ao salvar status colaborador"
        return output