from abc import ABC, abstractmethod
from typing import Callable


class HttpServer(ABC):
    @abstractmethod
    def on(self, method: str, url: str, callback: Callable) -> None: ...

    @abstractmethod
    def run(self) -> None: ...

    @abstractmethod
    def getServer(self):...
