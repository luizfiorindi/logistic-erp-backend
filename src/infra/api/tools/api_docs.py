from flask import Flask
from flask_swagger_ui import get_swaggerui_blueprint # type: ignore

app = Flask(__name__)

SWAGGER_URL = '/api/docs'
# API_URL = 'http://petstore.swagger.io/v2/swagger.json'
API_URL = "/static/openapi.yaml"

swaggerui_blueprint = get_swaggerui_blueprint(
    SWAGGER_URL,
    API_URL,
    config={'app_name': 'Autlog ERP API'},   
)

app.register_blueprint(swaggerui_blueprint)
print(app.root_path)
app.run()