import asyncio
import uuid
from typing import Dict, Optional
from datetime import datetime

from ..models.translation import TranslationRequest, TranslationResponse, LanguageCode
from ..models.file import FileInfo, FileStatus
from .ai_service import AIService
from ..utils.document_parser import DocumentParser
from ..utils.document_generator import DocumentGenerator

class TranslationService:
    """翻译服务"""
    
    def __init__(self, ai_service: AIService):
        self.ai_service = ai_service
        self.document_parser = DocumentParser()
        self.document_generator = DocumentGenerator()
        self.translation_tasks: Dict[str, TranslationResponse] = {}
    
    async def start_translation(self, 
                              file_info: FileInfo, 
                              request: TranslationRequest) -> TranslationResponse:
        """开始翻译任务"""
        
        task_id = str(uuid.uuid4())
        
        # 创建翻译响应
        response = TranslationResponse(
            task_id=task_id,
            status="pending",
            progress=0
        )
        
        # 保存任务状态
        self.translation_tasks[task_id] = response
        
        # 异步执行翻译
        asyncio.create_task(self._process_translation(task_id, file_info, request))
        
        return response
    
    async def _process_translation(self, 
                                 task_id: str, 
                                 file_info: FileInfo, 
                                 request: TranslationRequest):
        """处理翻译任务"""
        try:
            # 更新状态为处理中
            self.translation_tasks[task_id].status = "processing"
            self.translation_tasks[task_id].progress = 10
            
            # 解析文档内容
            content = await self.document_parser.parse_document(file_info.file_path, file_info.file_type)
            self.translation_tasks[task_id].progress = 30
            
            # 检测源语言（如果未指定）
            if not request.source_language:
                detected_lang = await self.ai_service.detect_language(content[:1000])
                request.source_language = detected_lang
            
            self.translation_tasks[task_id].progress = 40
            
            # 翻译内容
            translated_content = await self.ai_service.translate_text(
                content, 
                request.target_language, 
                request.source_language
            )
            
            self.translation_tasks[task_id].progress = 70
            
            # 生成翻译后的文档
            output_path = await self.document_generator.generate_document(
                translated_content,
                file_info.filename,
                file_info.file_type,
                request.preserve_formatting
            )
            
            self.translation_tasks[task_id].progress = 90
            
            # 更新任务状态
            self.translation_tasks[task_id].status = "completed"
            self.translation_tasks[task_id].progress = 100
            self.translation_tasks[task_id].download_url = f"/api/download/{task_id}"
            self.translation_tasks[task_id].preview_url = f"/api/preview/{task_id}"
            
        except Exception as e:
            # 处理错误
            self.translation_tasks[task_id].status = "failed"
            self.translation_tasks[task_id].message = str(e)
    
    def get_translation_status(self, task_id: str) -> Optional[TranslationResponse]:
        """获取翻译任务状态"""
        return self.translation_tasks.get(task_id)
    
    def get_all_tasks(self) -> Dict[str, TranslationResponse]:
        """获取所有翻译任务"""
        return self.translation_tasks