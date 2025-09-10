import os
from typing import Optional
from ..models.file import FileType

def get_file_type(filename: str) -> Optional[FileType]:
    """根据文件名获取文件类型"""
    if not filename:
        return None
    
    extension = os.path.splitext(filename)[1].lower()
    
    type_mapping = {
        '.pdf': FileType.PDF,
        '.docx': FileType.DOCX,
        '.pptx': FileType.PPTX
    }
    
    return type_mapping.get(extension)

def validate_file_size(file_size: int, max_size_mb: int = 50) -> bool:
    """验证文件大小"""
    max_size_bytes = max_size_mb * 1024 * 1024
    return file_size <= max_size_bytes

def get_file_extension(file_type: FileType) -> str:
    """根据文件类型获取扩展名"""
    extension_mapping = {
        FileType.PDF: '.pdf',
        FileType.DOCX: '.docx',
        FileType.PPTX: '.pptx'
    }
    
    return extension_mapping.get(file_type, '.txt')

def sanitize_filename(filename: str) -> str:
    """清理文件名，移除不安全字符"""
    import re
    # 移除或替换不安全字符
    filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
    # 限制文件名长度
    if len(filename) > 255:
        name, ext = os.path.splitext(filename)
        filename = name[:255-len(ext)] + ext
    
    return filename