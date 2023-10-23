from smtplib import SMTP_SSL
from email.message import EmailMessage
from src.domain.assets.email_html import EmailHtml

from src.domain.assets.environ_variables import EnvironVariables

        
class EmailService:
    def __init__(self) -> None:
        self.env_var = EnvironVariables()
        self._host = self.env_var.email_host
        self._port = self.env_var.email_port
        self._password = self.env_var.email_password
        self._from = self.env_var.email_from
        self._display_name = f"Email de Teste do Sistema Autlog<{self._from}>" if self.env_var.environment == "debug" else f'Sistema Autlog<{self._from}>'
        self._reply_to = "no-reply@autlog.com.br"
           
    def send_email(self, msg:EmailMessage) -> bool | str: 
        with SMTP_SSL(host=self._host, port=self._port) as smtp:
            try:
                smtp.login(user=self._from, password=self._password)
                smtp.send_message(msg=msg, from_addr=self._from)
                return True
            except Exception as e:
                    return repr(e)

    def add_email(self, to:str | tuple[str,...], 
                  body:str, 
                  subject:str, 
                  cc:str | tuple[str,...] = "", 
                  bcc:str | tuple[str,...] = "", 
                  content:str = "html"
                  ) -> bool:
         msg = EmailMessage()
         msg["From"] = self._display_name
         msg["To"] = to
         msg["reply-to"] = self._reply_to
         msg["Subject"] = subject
         if cc:
            msg["Cc"] = cc
         if bcc:
            msg["Bcc"] = bcc
         msg.set_content(body, content)
         if self.send_email(msg) is True:
             return True
         else: 
            return False
