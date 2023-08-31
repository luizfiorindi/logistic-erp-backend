from flask import Flask, request
from flask_cors import CORS # type:ignore
from src.infra.api.http.http_server import HttpServer
from typing import Callable



class FlaskHttpServer(HttpServer):
    def __init__(self, name: str) -> None:
        self.app = Flask(name)
        self.req = request
        CORS(self.app)
        
    def on(self, method: str, url: str, callback: Callable) -> None:
        self.app.add_url_rule(url, url, lambda: callback(req=self.req.get_json(), authorization=self.req.authorization, ip=self.req.remote_addr), methods=[method])
    
    def run(self) -> None:
        self.app.run(debug=True)
