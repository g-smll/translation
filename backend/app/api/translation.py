from fastapi import APIRouter, HTTPException, Depends
from typing import Dict

from ..services.translation_service import TranslationService
from ..services.file_service import FileService
from ..services.ai_service import AIService
from ..models.translation import TranslationRequest, TranslationResponse
from ..config import get_settings

router = APIRouter(prefix="/api/translation", tags=["翻译服务"])

# 依赖注入
def get_ai_service() -> AIService:
    settings = get_settings()
    return AIService(api_key=settings.ai_api_key, base_url=settings.ai_base_url, model=settings.ai_model)

def get_translation_service() -> TranslationService:
    ai_service = get_ai_service()
    return TranslationService(ai_service)

def get_file_service() -> FileService:
    return FileService()

@router.post("/start", response_model=TranslationResponse)
async def start_translation(
    request: TranslationRequest,
    translation_service: TranslationService = Depends(get_translation_service),
    file_service: FileService = Depends(get_file_service)
):
    """开始翻译任务"""
    # 获取文件信息
    file_info = file_service.get_file_info(request.file_id)
    if not file_info:
        raise HTTPException(status_code=404, detail="文件不存在")
    
    try:
        response = await translation_service.start_translation(file_info, request)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"翻译任务启动失败: {str(e)}")

@router.get("/status/{task_id}", response_model=TranslationResponse)
async def get_translation_status(
    task_id: str,
    translation_service: TranslationService = Depends(get_translation_service)
):
    """获取翻译任务状态"""
    response = translation_service.get_translation_status(task_id)
    if not response:
        raise HTTPException(status_code=404, detail="翻译任务不存在")
    return response

@router.get("/tasks", response_model=Dict[str, TranslationResponse])
async def get_all_tasks(
    translation_service: TranslationService = Depends(get_translation_service)
):
    """获取所有翻译任务"""
    return translation_service.get_all_tasks()

@router.delete("/task/{task_id}")
async def cancel_translation(
    task_id: str,
    translation_service: TranslationService = Depends(get_translation_service)
):
    """取消翻译任务"""
    response = translation_service.get_translation_status(task_id)
    if not response:
        raise HTTPException(status_code=404, detail="翻译任务不存在")
    
    if response.status in ["completed", "failed"]:
        raise HTTPException(status_code=400, detail="任务已完成或失败，无法取消")
    
    # TODO: 实现任务取消逻辑
    return {"message": "翻译任务已取消"}

@router.get("/languages")
async def get_supported_languages():
    """获取支持的语言列表"""
    return {
        "languages": [
            {"code": "zh", "name": "中文", "native_name": "中文"},
            {"code": "en", "name": "英文", "native_name": "English"},
            {"code": "ja", "name": "日文", "native_name": "日本語"},
            {"code": "ko", "name": "韩文", "native_name": "한국어"},
            {"code": "fr", "name": "法文", "native_name": "Français"},
            {"code": "de", "name": "德文", "native_name": "Deutsch"},
            {"code": "es", "name": "西班牙文", "native_name": "Español"},
            {"code": "ru", "name": "俄文", "native_name": "Русский"}
        ]
    }