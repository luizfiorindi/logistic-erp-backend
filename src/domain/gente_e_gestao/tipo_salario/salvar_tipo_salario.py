from src.domain.gente_e_gestao.tipo_salario.tipo_salario import TipoSalario
from src.domain.gente_e_gestao.tipo_salario.tipo_salario_repository import TipoSalarioRepository


class SalvarTipoSalario:
    def __init__(self, repository:TipoSalarioRepository) -> None:
        self.__repository = repository

    def execute(self, tipo_salario:TipoSalario, id_usuario:str) -> str | bool:
        validado = tipo_salario.valida_descricao()
        if validado is not None:
            return validado
        output = self.__repository.salvar(tipo_salario, id_usuario)
        if not output:
            return "Erro ao salvar tipo de salário"
        return output