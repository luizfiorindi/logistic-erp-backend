from src.domain.usuarios.notificacao_usuario import NotificacaoUsuario
from src.domain.usuarios.notificacoes_usuario_dto import NotificacoesUsuarioDTO
from src.domain.assets.assets import get_data_atual
from src.infra.database.database_connection import Connection


class NotificacoesUsuarioDTODataBase(NotificacoesUsuarioDTO):
    def __init__(self, connection: Connection) -> None:
        self.__connection = connection
    
    def consultar_notificacoes(self, id_usuario: str) -> list[NotificacaoUsuario] | None:
        statement = """SELECT iCODIGO_FN
                            , cNOME_FN
                            , cDESC_FN
                         FROM TB_FUNCAO
                              LEFT JOIN CAD_EMAIL ON TB_FUNCAO.iCODIGO_FN = CAD_EMAIL.iCOD_FN_CE
                          AND CAD_EMAIL.cCOD_US_CE = ?
                        WHERE CAD_EMAIL.iCOD_FN_CE IS NULL
                        ORDER BY cNOME_FN"""
        params = [id_usuario]
        rows = self.__connection.query(statement, params)
        if not rows:
            return None
        notificacoes:list[NotificacaoUsuario] = []
        for row in rows: # type: ignore
            notificacao = NotificacaoUsuario(
                id= row.iCODIGO_FN,
                nome= row.cNOME_FN,
                descricao= row.cDESC_FN
            )
            notificacoes.append(notificacao)
        return notificacoes

    
    def consultar_notificacoes_usuario(self, id_usuario: str) -> list[NotificacaoUsuario] | None:
        statement = """SELECT iCODIGO_FN
                            , cNOME_FN
                            , cDESC_FN
                            , CAD_EMAIL.CODIGO as id_cad_email
                         FROM TB_FUNCAO
                              LEFT JOIN CAD_EMAIL ON TB_FUNCAO.iCODIGO_FN = CAD_EMAIL.iCOD_FN_CE
                          AND CAD_EMAIL.cCOD_US_CE = ?
                        WHERE CAD_EMAIL.iCOD_FN_CE IS NOT NULL
                        ORDER BY cNOME_FN"""
        params = [id_usuario]
        rows = self.__connection.query(statement, params)
        if not rows:
            return None
        notificacoes:list[NotificacaoUsuario] = []
        for row in rows: # type: ignore
            notificacao = NotificacaoUsuario(
                id= row.iCODIGO_FN,
                nome= row.cNOME_FN,
                descricao= row.cDESC_FN,
                id_cad_email= row.id_cad_email
            )
            notificacoes.append(notificacao)
        return notificacoes
    
    def adicionar_notificacao(self, notificacao: NotificacaoUsuario, id_usuario: str, id_usuario_adm:str) -> bool:
        statement = """INSERT INTO CAD_EMAIL ( cCOD_US_CE
                                             , iCOD_FN_CE
                                             , cCOD_US_CAD_CE
                                             , dDAT_CAD_CE
                                             )
                        VALUES (?, ?, ?, ?)"""
        data = get_data_atual()
        params = [id_usuario, notificacao.id, id_usuario_adm, data]
        retorno = self.__connection.execute(statement, params)
        return retorno

    def remover_notificacao(self, notificacao: NotificacaoUsuario) -> bool:
        statement = """DELETE
                         FROM CAD_EMAIL
                        WHERE CODIGO = ?"""
        params = [notificacao.id_cad_email]
        retorno = self.__connection.execute(statement, params)
        return retorno