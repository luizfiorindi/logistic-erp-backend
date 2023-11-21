from src.domain.financeiro.bancos.banco import Banco
from src.domain.financeiro.bancos.banco_repository import BancoRepository
from src.infra.database.database_connection import Connection


class BancoRepositoryDataBase(BancoRepository):
    def __init__(self, connection: Connection) -> None:
        self.__connection = connection
    
    def salvar(self, banco: Banco) -> bool:
        statement = """insert into TB_BANCO ( iCODIGO_BC
                                            , cNOME_BC
                                            , cATIVO_BC
                                            )
                       values (?, ?, ?)"""
        id = banco.id
        nome = banco.nome
        ativo = banco.ativo
        params = [id, nome, ativo]
        retorno = self.__connection.execute(statement, params)
        return retorno
    
    def alterar(self, banco: Banco) -> bool:
        statement = """update TB_BANCO
                          set cNOME_BC = ?
                            , cATIVO_BC = ?
                        where iCODIGO_BC = ?"""
        id = banco.id
        nome = banco.nome
        ativo = banco.ativo
        params = [nome, ativo, id]
        retorno = self.__connection.execute(statement, params)
        return retorno
    
    def consultar(self, id: int) -> Banco | None:
        statement = """select iCODIGO_BC
                            , cNOME_BC
                            , cATIVO_BC
                         from TB_BANCO
                        where iCODIGO_BC = ?"""
        params = [id]
        row = self.__connection.query(statement, params)
        if not row:
            return None
        _ativo = True if row[0].cATIVO_BC == "1" else False
        _id = row[0].iCODIGO_BC
        _nome = row[0].cNOME_BC
        banco = Banco(_id, _nome, _ativo)
        return banco
    
    def consultar_varios(self) -> list[Banco] | None:
        statement = """select iCODIGO_BC
                            , cNOME_BC
                            , cATIVO_BC
                         from TB_BANCO"""
        params:list = []
        rows = self.__connection.query(statement, params)
        if not rows:
            return None
        bancos = []
        for row in rows: # type: ignore
            id = row.iCODIGO_BC
            nome = row.cNOME_BC
            ativo = True if row.cATIVO_BC == "1" else False
            bancos.append(Banco(id, nome, ativo))
        return bancos
    
    def excluir(self, id: int) -> bool:
        statement = """delete from TB_BANCO
                        where iCODIGO_BC = ?"""
        params = [id]
        retorno = self.__connection.execute(statement, params)
        return retorno