from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import os

from app.config import get_settings
from app.api.upload import router as upload_router
from app.api.translation import router as translation_router
from app.api.download import router as download_router

# 获取配置
settings = get_settings()

@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时创建必要的目录
    os.makedirs(settings.upload_dir, exist_ok=True)
    os.makedirs(settings.output_dir, exist_ok=True)
    
    print(f"🚀 {settings.app_name} v{settings.app_version} 启动成功")
    print(f"📁 上传目录: {settings.upload_dir}")
    print(f"📁 输出目录: {settings.output_dir}")
    
    yield
    
    print("👋 应用正在关闭...")

# 创建FastAPI应用
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="基于AI的文档翻译服务，支持PDF、Word、PowerPoint文件的智能翻译",
    lifespan=lifespan
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=settings.cors_methods,
    allow_headers=settings.cors_headers,
)

# 注册API路由
app.include_router(upload_router)
app.include_router(translation_router)
app.include_router(download_router)

# 静态文件服务（用于前端）
if os.path.exists("../frontend"):
    app.mount("/static", StaticFiles(directory="../frontend"), name="static")

@app.get("/")
async def root():
    """根路径"""
    return {
        "message": f"欢迎使用{settings.app_name}",
        "version": settings.app_version,
        "docs": "/docs",
        "health": "/api/health"
    }

@app.get("/api/info")
async def get_api_info():
    """获取API信息"""
    return {
        "app_name": settings.app_name,
        "version": settings.app_version,
        "supported_formats": [".pdf", ".docx", ".pptx"],
        "max_file_size_mb": settings.max_file_size_mb,
        "endpoints": {
            "upload": "/api/upload/",
            "translation": "/api/translation/",
            "download": "/api/download/",
            "health": "/api/health"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )