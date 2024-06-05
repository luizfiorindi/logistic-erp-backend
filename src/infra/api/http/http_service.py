from abc import ABC, abstractmethod


class HttpService(ABC):
    @abstractmethod
    def post(self, url: str, data: dict, header: dict | None): ...

    @abstractmethod
    def get(self, url: str, header: dict | None): ...
