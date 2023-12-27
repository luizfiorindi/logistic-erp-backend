from src.domain.usuarios.usuarios import Usuario
from src.infra.database.database_connection import Connection
from src.domain.usuarios.usuarios_dto import UsuarioDTO
from src.domain.assets.assets import get_data_atual


class UsuarioDTODataBase(UsuarioDTO):
    def __init__(self, connection: Connection) -> None:
        self.connection = connection
        super().__init__()

    def get_usuario(self, id_usuario: str) -> Usuario | None:
        usuario: Usuario | None = None
        rows = self.connection.query("select * from usuarios where codigo_us = ?", [id_usuario])
        if not rows:
            return None
        for row in rows: # type:ignore
            usuario = Usuario(
                id=row.codigo_us,
                nome=row.nome_us,
                email=row.email_us,
                altera_senha=True if row.cALTERA_SENHA_US == "1" else False,
                ponto_padrao=row.nCOD_PONTO_PADRAO_US,
                ativo=True if row.cAtivo == "1" else False,
                separador=True if row.cSEPARADOR == "1" else False,
                conferente=True if row.cCONFERENTE == "1" else False,
                data_altera_senha=row.dALTERACAO_SENHA_US
            )
        return usuario

    def set_usuario(self, usuario: Usuario, id_usuario_admin: str) -> bool | str:
        sql = """insert into usuarios ( codigo_us
                                 , nome_us
                                 , email_us
                                 , cAtivo
                                 , nCOD_PONTO_PADRAO_US
                                 , cSEPARADOR
                                 , cCONFERENTE
                                 , dDATA_CADASTRO_US
                                 , cUSER_CADASTRO_US
                                 , cALTERA_SENHA_US
                                 )
                         values (?,?,?,?,?,?,?,?,?,?)
              """
        separador = "1" if usuario.separador else "0"
        conferente = "1" if usuario.conferente else "0"
        ativo = "1" if usuario.ativo else "0"
        altera_senha = "1" if usuario.altera_senha else "0"
        data_cadastro = get_data_atual()
        params = [
            usuario.id,
            usuario.nome,
            usuario.email,
            ativo,
            usuario.ponto_padrao,
            separador,
            conferente,
            data_cadastro,
            id_usuario_admin,
            altera_senha
        ]
        retorno = self.connection.execute(sql, params)
        if not retorno:
            return "Usuário não pode ser salvo"
        if usuario.senha != "":
            senha_alterada = self.update_senha(usuario.id, usuario.senha)
            if senha_alterada is not True:
                return senha_alterada
        self.update_separador_conferente(usuario)
        return retorno

    def delete_usuario(self, id_usuario: str) -> bool | str:
        sql = "delete from usuarios where codigo_us = ?"
        params = [id_usuario]
        if not self.connection.execute(sql, params):
            return "Usuário não pode ser excluído"
        return True

    def update_usuario(self, usuario: Usuario, id_usuario_admin: str) -> bool | str:
        sql = """update usuarios
                    set nome_us = ?
                      , email_us = ?
                      , cAtivo = ?
                      , nCOD_PONTO_PADRAO_US = ?
                      , cSEPARADOR = ?
                      , cCONFERENTE = ?
                      , cALTERA_SENHA_US = ?
                      , dDATA_ALTERA_US = ?
                      , cUSER_ALTERA_US = ?
                  where codigo_us = ?
        """
        ativo = "1" if usuario.ativo else "0"
        separador = "1" if usuario.separador else "0"
        conferente = "1" if usuario.conferente else "0"
        altera_senha = "1" if usuario.altera_senha else "0"
        data_altera = get_data_atual()
        params = [
            usuario.nome,
            usuario.email,
            ativo,
            usuario.ponto_padrao,
            separador,
            conferente,
            altera_senha,
            data_altera,
            id_usuario_admin,
            usuario.id
        ]
        retorno = self.connection.execute(sql, params)
        if not retorno:
            return "Usuário não pode ser salvo"
        self.update_separador_conferente(usuario)
        return retorno

    def update_senha(self, id_usuario: str, nova_senha: str) -> bool | str:
        rows = self.connection.query("SET NOCOUNT on; EXEC PROC_ALTERA_SENHA ?, ?, ?, ?", [id_usuario, "", nova_senha, "1"])
        if not rows:
            return "Dados não processados"
        for row in rows: # type:ignore
            if row.cACESSO == "0" or row.cALTERADO == "0":
                return row.cMSG
        return True

    def get_usuarios(self) -> list[Usuario] | None:
        usuarios: list[Usuario] = []
        rows = self.connection.query("select * from usuarios order by codigo_us",[])
        if not rows:
            return None
        for row in rows: # type:ignore
            usuarios.append(Usuario(
                id=row.codigo_us,
                nome=row.nome_us,
                email=row.email_us,
                altera_senha=True if row.cALTERA_SENHA_US == "1" else False,
                ponto_padrao=row.nCOD_PONTO_PADRAO_US,
                ativo=True if row.cAtivo == "1" else False,
                separador=True if row.cSEPARADOR == "1" else False,
                conferente=True if row.cCONFERENTE == "1" else False,
                data_altera_senha=row.dALTERACAO_SENHA_US
            ))
        return usuarios

    def update_separador_conferente(self, usuario:Usuario) -> bool | str:
        statement = "SET NOCOUNT on; EXEC PROC_INSERT_ALTER_SEPARADOR_CONFERENTE ?, ?, ?"
        sep = usuario.separador if usuario.ativo else False
        conf = usuario.conferente if usuario.ativo else False
        params = [sep, conf, usuario.id]
        rows = self.connection.query(statement, params)
        if not rows:
            return 'Dados não processados'
        msg = rows[0].MSG
        if msg != "":
            return msg
        return True
        