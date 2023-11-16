from flask import Flask, request
from flask_cors import CORS  # type:ignore
from src.infra.api.http.http_server import HttpServer
from typing import Callable
from src.infra.api.http.http_request import HttpRequest


class FlaskHttpServer(HttpServer):
    def __init__(self, name: str) -> None:
        self.app = Flask(name)
        self.req = request
        CORS(self.app)

    def on(self, method: str, url: str, callback: Callable) -> None:
        self.app.add_url_rule(url, url, lambda: callback(http_request=HttpRequest(req=request)), methods=[method])

    def run(self) -> None:
        self.app.run(debug=True)

    def getServer(self):
        return self.app
