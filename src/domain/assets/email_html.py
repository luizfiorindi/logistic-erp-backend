class EmailHtml:
    def __init__(self) -> None:
        self._body = ""
        self._html = ""
        
    @property
    def body(self):
        return self._body
    
    @body.setter
    def body(self, body:str):
        self._body = body

    @property
    def get_html(self):
        self._html = f"""<html>
    <head>
        <meta content="charset=utf-8"/>
        <title>Autlog Sistema de Avisos</title>
    </head>
    <body>
        <p><img src="https://matriz.autlog.com.br/autlog/system/imagens/logo_peq.jpg" width="108" height="108"/></p>
        {self._body}
    </body>
</html>"""
        return self._html
