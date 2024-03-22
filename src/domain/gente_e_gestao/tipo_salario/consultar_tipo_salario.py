from src.domain.gente_e_gestao.tipo_salario.tipo_salario import TipoSalario
from src.domain.gente_e_gestao.tipo_salario.tipo_salario_repository import TipoSalarioRepository


class ConsultarTipoSalario:
    def __init__(self, repository:TipoSalarioRepository) -> None:
        self.__repository = repository
    
    def execute(self, id:int, desc:str = "") -> str | TipoSalario:
        output = self.__repository.consultar(id, desc)
        if output is None:
            return "Tipo de salário não cadastrado"
        return output