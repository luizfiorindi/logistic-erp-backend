from src.infra.api import main_api

http_server = main_api.core_module.get_httpserver

app = http_server.getServer()

if __name__ == "__main__":
    http_server.run()