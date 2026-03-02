from django.core.files.storage import default_storage
from django.http import HttpRequest
from .interfaces import ImageStorage 

class ImageLocalStorage(ImageStorage):

    def save(self, file, filename: str) -> str:
        file_path = default_storage.save(
            f'uploaded_images/{filename}',
            file
        )
        return default_storage.url(file_path)

    def delete(self, filename: str) -> None:
        default_storage.delete(f'uploaded_images/{filename}')

    def exists(self, filename: str) -> bool:
        return default_storage.exists(f'uploaded_images/{filename}')