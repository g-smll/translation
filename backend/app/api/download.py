from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import FileResponse
import os

from ..services.translation_service import TranslationService
from ..services.ai_service import AIService
from ..config import get_settings

router = APIRouter(prefix="/api", tags=["文件下载"])

# 依赖注入
def get_ai_service() -> AIService:
    settings = get_settings()
    return AIService(api_key=settings.openai_api_key, base_url=settings.openai_base_url)

def get_translation_service() -> TranslationService:
    ai_service = get_ai_service()
    return TranslationService(ai_service)

@router.get("/download/{task_id}")
async def download_translated_file(
    task_id: str,
    translation_service: TranslationService = Depends(get_translation_service)
):
    """下载翻译后的文件"""
    # 获取翻译任务状态
    response = translation_service.get_translation_status(task_id)
    if not response:
        raise HTTPException(status_code=404, detail="翻译任务不存在")
    
    if response.status != "completed":
        raise HTTPException(status_code=400, detail="翻译任务尚未完成")
    
    # TODO: 从任务中获取实际的文件路径
    # 这里需要在TranslationResponse模型中添加file_path字段
    # 或者在translation_service中维护task_id到文件路径的映射
    
    # 临时实现：假设文件存储在outputs目录
    file_path = f"outputs/{task_id}_translated.pdf"  # 这需要根据实际情况调整
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="翻译文件不存在")
    
    # 获取原始文件名用于下载
    filename = os.path.basename(file_path)
    
    return FileResponse(
        path=file_path,
        filename=filename,
        media_type='application/octet-stream'
    )

@router.get("/preview/{task_id}")
async def preview_translated_file(
    task_id: str,
    translation_service: TranslationService = Depends(get_translation_service)
):
    """预览翻译后的文件内容"""
    # 获取翻译任务状态
    response = translation_service.get_translation_status(task_id)
    if not response:
        raise HTTPException(status_code=404, detail="翻译任务不存在")
    
    if response.status != "completed":
        raise HTTPException(status_code=400, detail="翻译任务尚未完成")
    
    # TODO: 实现文件预览功能
    # 可以返回文件的前几页内容或者缩略图
    # 对于不同文件类型，预览方式可能不同
    
    return {
        "task_id": task_id,
        "preview_type": "text",
        "content": "这里是翻译后文件的预览内容...",
        "message": "预览功能正在开发中"
    }

@router.get("/health")
async def health_check():
    """健康检查接口"""
    return {
        "status": "healthy",
        "message": "AI翻译服务运行正常",
        "version": "1.0.0"
    }