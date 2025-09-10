import requests
import asyncio
from typing import Optional, List
from ..models.translation import LanguageCode

class AIService:
    """AI翻译服务"""
    
    def __init__(self, api_key: str, base_url: Optional[str] = None, model: str = "Pro/deepseek-ai/DeepSeek-V3.1"):
        self.api_key = api_key
        self.base_url = base_url or "https://api.siliconflow.cn/v1/chat/completions"
        self.model = model
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
    
    async def translate_text(self, 
                           text: str, 
                           target_language: LanguageCode,
                           source_language: Optional[LanguageCode] = None) -> str:
        """翻译文本"""
        
        # 构建提示词
        if source_language:
            prompt = f"请将以下{self._get_language_name(source_language)}文本翻译为{self._get_language_name(target_language)}，保持原文格式和专业术语的准确性：\n\n{text}"
        else:
            prompt = f"请将以下文本翻译为{self._get_language_name(target_language)}，保持原文格式和专业术语的准确性：\n\n{text}"
        
        try:
            payload = {
                "model": self.model,
                "thinking_budget": 4096,
                "top_p": 0.7,
                "messages": [
                    {"role": "system", "content": "你是一个专业的翻译助手，擅长准确翻译各种文档内容。"},
                    {"role": "user", "content": prompt}
                ]
            }
            
            # 使用 asyncio 运行同步请求
            loop = asyncio.get_event_loop()
            response = await loop.run_in_executor(
                None, 
                lambda: requests.post(self.base_url, json=payload, headers=self.headers)
            )
            
            if response.status_code == 200:
                result = response.json()
                return result['choices'][0]['message']['content'].strip()
            else:
                raise Exception(f"API请求失败: {response.status_code} - {response.text}")
        
        except Exception as e:
            raise Exception(f"翻译失败: {str(e)}")
    
    async def detect_language(self, text: str) -> LanguageCode:
        """检测文本语言"""
        try:
            payload = {
                "model": self.model,
                "thinking_budget": 2048,
                "top_p": 0.3,
                "messages": [
                    {"role": "system", "content": "你是一个语言检测助手，请识别文本的语言并返回对应的语言代码。"},
                    {"role": "user", "content": f"请识别以下文本的语言，只返回语言代码(zh/en/ja/ko/fr/de/es/ru)：\n\n{text[:500]}"}
                ]
            }
            
            loop = asyncio.get_event_loop()
            response = await loop.run_in_executor(
                None, 
                lambda: requests.post(self.base_url, json=payload, headers=self.headers)
            )
            
            if response.status_code == 200:
                result = response.json()
                detected = result['choices'][0]['message']['content'].strip().lower()
            else:
                return LanguageCode.ENGLISH  # 检测失败时返回默认语言
            
            # 映射到支持的语言代码
            language_map = {
                'zh': LanguageCode.CHINESE,
                'en': LanguageCode.ENGLISH,
                'ja': LanguageCode.JAPANESE,
                'ko': LanguageCode.KOREAN,
                'fr': LanguageCode.FRENCH,
                'de': LanguageCode.GERMAN,
                'es': LanguageCode.SPANISH,
                'ru': LanguageCode.RUSSIAN
            }
            
            return language_map.get(detected, LanguageCode.ENGLISH)
        
        except Exception:
            return LanguageCode.ENGLISH  # 默认返回英语
    
    def _get_language_name(self, language_code: LanguageCode) -> str:
        """获取语言名称"""
        language_names = {
            LanguageCode.CHINESE: "中文",
            LanguageCode.ENGLISH: "英文",
            LanguageCode.JAPANESE: "日文",
            LanguageCode.KOREAN: "韩文",
            LanguageCode.FRENCH: "法文",
            LanguageCode.GERMAN: "德文",
            LanguageCode.SPANISH: "西班牙文",
            LanguageCode.RUSSIAN: "俄文"
        }
        return language_names.get(language_code, "英文")