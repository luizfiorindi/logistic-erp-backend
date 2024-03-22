from src.domain.assets.assets import get_data_atual
from src.domain.gente_e_gestao.tipo_salario.tipo_salario import TipoSalario
from src.domain.gente_e_gestao.tipo_salario.tipo_salario_repository import TipoSalarioRepository
from src.infra.database.database_connection import Connection


class TipoSalarioRepositoryDataBase(TipoSalarioRepository):
    def __init__(self, connection:Connection) -> None:
        self.__connection = connection

    def salvar(self, tipo_salario: TipoSalario, id_usuario:str) -> bool:
        statement = """insert into TB_TIPO_SALARIO ( cDESC_TS
                                                   , cATIVO_TS
                                                   , cCOD_US_DIG_TS
                                                   )
                       values (?, ?, ?)"""
        params = [
            tipo_salario.descricao,
            tipo_salario.ativo,
            id_usuario
        ]
        output = self.__connection.execute(statement, params)
        return output
    
    def alterar(self, tipo_salario: TipoSalario, id_usuario: str) -> bool:
        statement = """update TB_TIPO_SALARIO
                          set cATIVO_TS = ?
                            , dDAT_ALT_TS = ?
                            , cCOD_US_ALT_TS = ?
                        where iCODIGO_TS = ?"""
        data_atual = get_data_atual()
        params = [
            tipo_salario.ativo,
            data_atual,
            id_usuario,
            tipo_salario.id
        ]
        output = self.__connection.execute(statement, params)
        return output
    
    def excluir(self, id: int) -> bool:
        statement = """delete from TB_TIPO_SALARIO
                        where iCODIGO_TS = ?"""
        params = [id]
        output = self.__connection.execute(statement, params)
        return output
    
    def consultar(self, id: int, desc: str = '') -> TipoSalario | None:
        statement = """select iCODIGO_TS
                            , cDESC_TS
                            , cATIVO_TS
                         from TB_TIPO_SALARIO
                        where """
        params = []
        if id > 0:
            statement += "iCODIGO_TS = ?"
            params.append(id)
        else:
            statement += "cDESC_TS = ?"
            params.append(desc) # type:ignore
        row = self.__connection.query(statement, params)
        if not row:
            return None
        id = row[0].iCODIGO_TS
        desc = row[0].cDESC_TS
        ativo = True if row[0].cATIVO_TS == "1" else False
        tipo_salario = TipoSalario(id, desc, ativo)
        return tipo_salario
    
    def consultar_varios(self) -> list[TipoSalario] | None:
        statement = """select iCODIGO_TS
                            , cDESC_TS
                            , cATIVO_TS
                         from TB_TIPO_SALARIO"""
        params:list = []
        rows = self.__connection.query(statement, params)
        if not rows:
            return None
        tipo_salario_list:list[TipoSalario] = []
        for row in rows:
            id = row.iCODIGO_TS
            desc = row.cDESC_TS
            ativo = True if row.cATIVO_TS == "1" else False
            tipo_salario = TipoSalario(id, desc, ativo)
            tipo_salario_list.append(tipo_salario)
        return tipo_salario_list
