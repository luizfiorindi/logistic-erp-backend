from abc import ABC, abstractmethod


class JWTInterface(ABC):
    @abstractmethod
    def encode(self, payload: dict, secret: str, algorithm: str) -> str:...

    @abstractmethod
    def decode(self, encoded_jwt: str, secret: str, algorithm: str, options: dict | None = None) -> dict | None:...
