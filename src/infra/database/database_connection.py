from abc import ABC, abstractmethod


class Connection(ABC):
    @abstractmethod
    def query(self, statement: str, params: list): ...

    @abstractmethod
    def execute(self, statement: str, params: list) -> bool: ...

    @abstractmethod
    def close(self) -> None: ...
