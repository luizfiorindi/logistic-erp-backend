from src.infra.api.http.http_service import HttpService
import requests  # type: ignore


class RequestsHttpService(HttpService):
    def post(self, url: str, data: dict, header: dict | None):
<<<<<<< Updated upstream
=======
        # if header is None:
        #    output = requests.post(url=url, json=data)
        # else:
>>>>>>> Stashed changes
        output = requests.post(url=url, json=data, headers=header)
        return output

    def get(self, url: str, header: dict | None):
        output = requests.get(url=url, headers=header)
        return output
