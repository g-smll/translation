# API module
from .upload import router as upload_router
from .translation import router as translation_router
from .download import router as download_router

__all__ = ['upload_router', 'translation_router', 'download_router']