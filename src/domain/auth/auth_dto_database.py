from src.domain.auth.auth_dto import AuthDTO
from src.infra.database.database_connection import Connection
from random import randint
from src.domain.assets.assets import get_data_atual


class AuthDTODataBase(AuthDTO):
    def __init__(self, connection: Connection) -> None:
        self.connection = connection
        super().__init__()

    def valida_login(self, id_usuario: str, senha: str) -> dict:
        rows = self.connection.query("SET NOCOUNT on; EXEC PROC_VALIDA_SENHA ?, ?", [id_usuario, senha])
        acesso = {"cACESSO": "0", "cEXPIRADO": "0", "cMSG": "Dados não processados"}
        if not rows:
            return acesso
        for row in rows:
            acesso["cACESSO"] = row.cACESSO
            acesso["cEXPIRADO"] = row.cEXPIRADO
            acesso["cMSG"] = row.cMSG
        return acesso

    def altera_senha(self, id_usuario: str, senha_atual: str, senha_nova: str) -> bool | str:
        rows = self.connection.query("SET NOCOUNT on; EXEC PROC_ALTERA_SENHA ?, ?, ?", [id_usuario, senha_atual, senha_nova])
        if not rows:
            return "Dados não processados"
        for row in rows:
            if row.cACESSO == "0" or row.cALTERADO == "0":
                return row.cMSG
        return True

    def get_usuario_acessos(self, id_usuario: str) -> dict | None:
        sql = "SET NOCOUNT on; EXEC PROC_BUSCA_PERFIL_ACESSO ?"
        params = [id_usuario]
        rows = self.connection.query(sql, params)
        retorno = {}
        if not rows:
            return None
        for row in rows:
            for column in row.cursor_description:
                column_name = column[0]
                retorno[column_name] = row.__getattribute__(column_name)
        return retorno

    def gera_token_recupera_senha(self, id_usuario: str, ip: str) -> None | str:
        codigo_random = str(randint(1, 1000000))
        codigo_random = codigo_random.zfill(6)
        data_atual = get_data_atual()
        id_usuario = id_usuario.upper()
        retorno = self.connection.execute("INSERT INTO TB_RECUPERA_SENHA (cCODIGO_RS, cCOD_US_RS, dDAT_RS, cIP_RS) VALUES(?,?,?,?)", [codigo_random, id_usuario, data_atual, ip])
        if not retorno:
            return None
        else:
            return codigo_random

    def valida_token_senha(self, id_usuario: str, token: str) -> bool:
        data_atual = get_data_atual()
        sql = "SELECT TOP 1 cCODIGO_RS FROM TB_RECUPERA_SENHA INNER JOIN USUARIOS ON CODIGO_US = cCOD_US_RS WHERE cCOD_US_RS = ? AND dDAT_RS >= ?-Convert(DATETIME,'1900-01-01 00:30:00') AND dALTERACAO_SENHA_US < dDAT_RS ORDER BY dDAT_RS DESC"
        id_usuario = id_usuario.upper()
        rows = self.connection.query(sql, [id_usuario, data_atual])
        if not rows:
            return False
        else:
            for row in rows:
                if row.cCODIGO_RS == token:
                    return True
        return False

    def altera_senha_token(self, id_usuario: str, nova_senha: str) -> bool | str:
        rows = self.connection.query("SET NOCOUNT on; EXEC PROC_ALTERA_SENHA ?, '', ?, '1'", [id_usuario, nova_senha])
        if not rows:
            return "Dados não processados"
        for row in rows:
            if row.cACESSO == "0" or row.cALTERADO == "0":
                return row.cMSG
        return True
