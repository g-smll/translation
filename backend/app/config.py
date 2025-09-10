from pydantic_settings import BaseSettings
from typing import Optional
from functools import lru_cache

class Settings(BaseSettings):
    """应用配置"""
    
    # 应用基本配置
    app_name: str = "AI文档翻译服务"
    app_version: str = "1.0.0"
    debug: bool = False
    
    # 服务器配置
    host: str = "0.0.0.0"
    port: int = 8000
    
    # AI服务配置 (SiliconFlow)
    ai_api_key: str
    ai_base_url: Optional[str] = "https://api.siliconflow.cn/v1/chat/completions"
    ai_model: str = "Pro/deepseek-ai/DeepSeek-V3.1"
    
    # 文件配置
    upload_dir: str = "uploads"
    output_dir: str = "outputs"
    max_file_size_mb: int = 50
    allowed_file_types: list = [".pdf", ".docx", ".pptx"]
    
    # 数据库配置（预留）
    database_url: Optional[str] = None
    
    # Redis配置（预留）
    redis_url: Optional[str] = None
    
    # 安全配置
    secret_key: str = "your-secret-key-here"
    access_token_expire_minutes: int = 30
    
    # CORS配置
    cors_origins: list = ["*"]
    cors_methods: list = ["*"]
    cors_headers: list = ["*"]
    
    class Config:
        env_file = "../.env"
        env_file_encoding = "utf-8"

@lru_cache()
def get_settings() -> Settings:
    """获取配置实例（单例模式）"""
    return Settings()