import os
from ..models.file import FileType

class DocumentParser:
    """文档解析器"""
    
    async def parse_document(self, file_path: str, file_type: FileType) -> str:
        """解析文档内容"""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        if file_type == FileType.PDF:
            return await self._parse_pdf(file_path)
        elif file_type == FileType.DOCX:
            return await self._parse_docx(file_path)
        elif file_type == FileType.PPTX:
            return await self._parse_pptx(file_path)
        else:
            raise ValueError(f"不支持的文件类型: {file_type}")
    
    async def _parse_pdf(self, file_path: str) -> str:
        """解析PDF文件"""
        try:
            import pypdf
            
            with open(file_path, 'rb') as file:
                pdf_reader = pypdf.PdfReader(file)
                text = ""
                
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    text += page.extract_text() + "\n\n"
                
                return text.strip()
        
        except Exception as e:
            raise Exception(f"PDF解析失败: {str(e)}")
    
    async def _parse_docx(self, file_path: str) -> str:
        """解析DOCX文件"""
        try:
            from docx import Document
            
            doc = Document(file_path)
            text = ""
            
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():
                    text += paragraph.text + "\n\n"
            
            # 解析表格内容
            for table in doc.tables:
                for row in table.rows:
                    row_text = "\t".join([cell.text for cell in row.cells])
                    text += row_text + "\n"
                text += "\n"
            
            return text.strip()
        
        except Exception as e:
            raise Exception(f"DOCX解析失败: {str(e)}")
    
    async def _parse_pptx(self, file_path: str) -> str:
        """解析PPTX文件"""
        try:
            from pptx import Presentation
            
            prs = Presentation(file_path)
            text = ""
            
            for slide_num, slide in enumerate(prs.slides, 1):
                text += f"=== 幻灯片 {slide_num} ===\n\n"
                
                for shape in slide.shapes:
                    if hasattr(shape, "text") and shape.text.strip():
                        text += shape.text + "\n\n"
                
                text += "\n"
            
            return text.strip()
        
        except Exception as e:
            raise Exception(f"PPTX解析失败: {str(e)}")