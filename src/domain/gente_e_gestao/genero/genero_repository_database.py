from src.domain.assets.assets import get_data_atual
from src.domain.gente_e_gestao.genero.genero import Genero
from src.domain.gente_e_gestao.genero.genero_repository import GeneroRepository
from src.infra.database.database_connection import Connection


class GeneroRepositoryDataBase(GeneroRepository):
    def __init__(self, connection:Connection) -> None:
        self.__connection = connection
    
    def salvar(self, genero: Genero, id_usuario: str) -> bool:
        statement = """insert into TB_GENERO ( cDESC_GE
                                             , cATIVO_GE                                                                                         
                                             , cCOD_US_DIG_GE
                                             )
                       values (?, ?, ?)"""
        params = [genero.descricao, genero.ativo, id_usuario]
        output = self.__connection.execute(statement, params)
        return output
    
    def alterar(self, genero: Genero, id_usuario: str) -> bool:
        statement = """update TB_GENERO
                          set cATIVO_GE = ?
                            , dDAT_ALT_GE = ?
                            , cCOD_US_ALT_GE = ?
                        where iCODIGO_GE = ?"""
        data_altera = get_data_atual()
        params = [genero.ativo, data_altera, id_usuario, genero.id]
        output = self.__connection.execute(statement, params)
        return output
    
    def excluir(self, id: int) -> bool:
        statement = """delete from TB_GENERO
                        where iCODIGO_GE = ?"""
        params = [id]
        output = self.__connection.execute(statement, params)
        return output
    
    def consultar(self, id: int, descricao: str = "") -> Genero | None:
        statement = """select iCODIGO_GE
                            , cDESC_GE
                            , cATIVO_GE
                         from TB_GENERO where """
        params = []
        if id > 0:
            statement += "iCODIGO_GE = ?"
            params.append(id)
        else:
            statement += "cDESC_GE = ?"
            params.append(descricao) # type:ignore
        rows = self.__connection.query(statement, params)
        if not rows:
            return None
        _id = rows[0].iCODIGO_GE
        _desc = rows[0].cDESC_GE
        _ativo = True if rows[0].cATIVO_GE == "1" else False
        genero = Genero(_id, _desc, _ativo)
        return genero
    
    def consultar_varios(self) -> list[Genero] | None:
        statement = """select iCODIGO_GE
                            , cDESC_GE
                            , cATIVO_GE
                         from TB_GENERO
                         order by cDESC_GE"""
        rows = self.__connection.query(statement, [])
        if not rows:
            return None
        generos = []
        for row in rows: # type:ignore
            id = row.iCODIGO_GE
            desc = row.cDESC_GE
            ativo = True if row.cATIVO_GE == "1" else False
            genero = Genero(id, desc, ativo)
            generos.append(genero)
        return generos
