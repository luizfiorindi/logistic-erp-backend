from src.infra.database.database_connection import Connection


class EnviaEmail:
    def __init__(self, recipients: str, copy_recipients: str | None, subject: str, body: str, connection: Connection) -> None:
        self.recipients = recipients
        self.copy_recipients = copy_recipients
        self.subject = subject
        self.body = body
        self.connection = connection

    def enviar_email(self) -> bool:
        sql = "SET NOCOUNT ON; EXEC MSDB.DBO.SP_SEND_DBMAIL @recipients = ?,@copy_recipients = ?,@subject = ?,@body = ?,@body_format = 'HTML',@reply_to = 'noreply@autlog.com.br' "
        params = [self.recipients,
                  self.copy_recipients,
                  self.subject,
                  self.body
                  ]
        return self.connection.execute(sql, params)
