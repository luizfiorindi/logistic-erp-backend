from pathlib import Path
from src.domain.assets.environ_variables import EnvironVariables
from src.domain.assets.export_xls import InputXLS, set_xls
from src.infra.api.http.http_request import HttpRequest


class ExportXLSAPIController:
    def __init__(self, env_var:EnvironVariables) -> None:
        self.__env_var = env_var

    def export_xls(self, http_request:HttpRequest):
        data:dict = http_request.data
        _columns = data.get("columns")
        _data = data.get("data")
        _name = data.get("name")
        if _columns is None or _data is None or _name is None:
            return {"msg": "Parâmetros incorretos"}, 415
        try:
            input = InputXLS({
                "columns": _columns,
                "data": _data,
                "name": _name,
                "file_path": Path(self.__env_var.storage_path),
            })
        except:
            return {"msg": "Parâmetros incorretos"}, 415
        output = set_xls(input)
        if output["error"] is True:
            return {"msg": output["error_msg"]}, 400
        storage_url = self.__env_var.storage_url
        link = f"{storage_url}/{output['name']}.xlsx"
        return {"link": link}