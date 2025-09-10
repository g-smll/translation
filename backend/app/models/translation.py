from pydantic import BaseModel
from typing import Optional, List
from enum import Enum

class LanguageCode(str, Enum):
    """支持的语言代码"""
    CHINESE = "zh"
    ENGLISH = "en"
    JAPANESE = "ja"
    KOREAN = "ko"
    FRENCH = "fr"
    GERMAN = "de"
    SPANISH = "es"
    RUSSIAN = "ru"

class TranslationRequest(BaseModel):
    """翻译请求模型"""
    file_id: str
    source_language: Optional[LanguageCode] = None  # 自动检测
    target_language: LanguageCode
    preserve_formatting: bool = True

class TranslationResponse(BaseModel):
    """翻译响应模型"""
    task_id: str
    status: str  # pending, processing, completed, failed
    progress: int = 0  # 0-100
    message: Optional[str] = None
    download_url: Optional[str] = None
    preview_url: Optional[str] = None