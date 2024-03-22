from src.domain.gente_e_gestao.tipo_salario.tipo_salario_repository import TipoSalarioRepository


class ExcluirTipoSalario:
    def __init__(self, repository:TipoSalarioRepository) -> None:
        self.__repository = repository

    def execute(self, id:int) -> str | bool:
        cons_tipo_salario = self.__repository.consultar(id)
        if cons_tipo_salario is None:
            return "Tipo de salário não cadastrado"
        output = self.__repository.excluir(id)
        if not output:
            return "Erro ao excluir tipo de salário"
        return output