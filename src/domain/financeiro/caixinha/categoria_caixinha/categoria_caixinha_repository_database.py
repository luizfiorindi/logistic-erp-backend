from src.domain.assets.assets import get_data_atual
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha import CategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository import CategoriaCaixinhaRepository
from src.infra.database.database_connection import Connection


class CategoriaCaixinhaRepositoryDataBase(CategoriaCaixinhaRepository):
    def __init__(self, connection:Connection) -> None:
        self.__connection = connection
    
    def salvar(self, categoria: CategoriaCaixinha) -> bool:
        statement = """insert into TB_CATEGORIA_CAIXINHA ( cDESC_CCX
                                                         , cATIVO_CCX
                                                         , cCOD_US_DIG_CCX
                                                         )
                       values (?, ?, ?)"""
        desc = categoria.descricao
        ativo = categoria.ativo
        id_usuario = categoria.id_usuario        
        params = [desc, ativo, id_usuario]
        output = self.__connection.execute(statement, params)
        return output

    def alterar(self, categoria: CategoriaCaixinha) -> bool:
        statement = """update TB_CATEGORIA_CAIXINHA
                          set cDESC_CCX = ?
                            , cATIVO_CCX = ?
                            , CDAT_ALT_CCX = ?
                            , cCOD_US_ALT_CCX = ?
                        where iCODIGO_CCX = ?"""
        id = categoria.id
        desc = categoria.descricao
        ativo = categoria.ativo
        id_usuario = categoria.id_usuario
        data = get_data_atual()
        params = [desc, ativo, data, id_usuario, id]
        output = self.__connection.execute(statement, params)
        return output
    
    def excluir(self, id: int) -> bool:
        statement = """delete from TB_CATEGORIA_CAIXINHA
                        where iCODIGO_CCX = ?"""
        params = [id]
        output = self.__connection.execute(statement, params)
        return output
    
    def consultar(self, id: int, desc: str = "") -> CategoriaCaixinha | None:
        sql_where = "iCODIGO_CCX = ?" if id > 0 else "cDESC_CCX = ?"
        statement = f"""select top 1 iCODIGO_CCX
                             , cDESC_CCX
                             , cATIVO_CCX
                         from TB_CATEGORIA_CAIXINHA
                        where {sql_where}
                        order by cDESC_CCX"""
        param = id if id > 0 else desc
        params = [param]
        row = self.__connection.query(statement, params)
        if not row:
            return None
        _id = row[0].iCODIGO_CCX
        descricao = row[0].cDESC_CCX
        ativo = True if row[0].cATIVO_CCX == "1" else False
        categoria = CategoriaCaixinha(_id, descricao, ativo, "")
        return categoria
    
    def consultar_varios(self) -> list[CategoriaCaixinha] | None:
        statement = """select iCODIGO_CCX
                            , cDESC_CCX
                            , cATIVO_CCX
                         from TB_CATEGORIA_CAIXINHA 
                        order by cDESC_CCX"""
        params = [] # type:ignore
        rows = self.__connection.query(statement, params)
        if not rows:
            return None
        categorias = []
        for row in rows: # type:ignore
            id = row.iCODIGO_CCX
            desc = row.cDESC_CCX
            ativo = True if row.cATIVO_CCX == "1" else False
            categoria = CategoriaCaixinha(id, desc, ativo, "")
            categorias.append(categoria)
        return categorias



