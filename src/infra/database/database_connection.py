from abc import ABC, abstractmethod


class Connetion(ABC):
    @abstractmethod
    def query(self, statement: str, params: list):...

    @abstractmethod
    def close(self):...