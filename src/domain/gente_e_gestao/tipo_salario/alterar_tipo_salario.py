from src.domain.gente_e_gestao.tipo_salario.tipo_salario import TipoSalario
from src.domain.gente_e_gestao.tipo_salario.tipo_salario_repository import TipoSalarioRepository


class AlterarTipoSalario:
    def __init__(self, repository:TipoSalarioRepository) -> None:
        self.__repository = repository

    def execute(self, tipo_salario:TipoSalario, id_usuario:str) -> str | bool:
        validado = tipo_salario.valida_descricao()
        if validado is not None:
            return validado
        cons_ts = self.__repository.consultar(tipo_salario.id)
        if cons_ts is None:
            return "Tipo de salário não cadastrado"
        output = self.__repository.alterar(tipo_salario, id_usuario)
        if not output:
            return "Erro ao alterar tipo de salário"
        return output