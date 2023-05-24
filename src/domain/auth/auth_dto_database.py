from src.domain.auth.auth_dto import AuthDTO
from src.infra.database.database_connection import Connection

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