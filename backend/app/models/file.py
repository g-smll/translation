from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum

class FileType(str, Enum):
    """支持的文件类型"""
    PDF = "pdf"
    DOCX = "docx"
    PPTX = "pptx"

class FileStatus(str, Enum):
    """文件处理状态"""
    UPLOADED = "uploaded"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

class FileInfo(BaseModel):
    """文件信息模型"""
    file_id: str
    filename: str
    file_type: FileType
    file_size: int  # bytes
    upload_time: datetime
    status: FileStatus = FileStatus.UPLOADED
    file_path: str
    page_count: Optional[int] = None
    error_message: Optional[str] = None