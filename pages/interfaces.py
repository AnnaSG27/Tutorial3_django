from abc import ABC, abstractmethod
from django.http import HttpRequest
from typing import BinaryIO

class ImageStorage(ABC):

    @abstractmethod
    def save(self, file: BinaryIO, filename: str) -> str:
        """
        Save a file and return its public URL.
        """
        pass

    @abstractmethod
    def delete(self, filename: str) -> None:
        """
        Delete a stored file.
        """
        pass

    @abstractmethod
    def exists(self, filename: str) -> bool:
        """
        Check if a file exists.
        """
        pass