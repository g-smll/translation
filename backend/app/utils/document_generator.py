import os
from ..models.file import FileType
from .file_utils import get_file_extension, sanitize_filename

class DocumentGenerator:
    """文档生成器"""
    
    def __init__(self, output_dir: str = "outputs"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    async def generate_document(self, 
                              content: str, 
                              original_filename: str, 
                              file_type: FileType,
                              preserve_formatting: bool = True) -> str:
        """生成翻译后的文档"""
        
        # 生成输出文件名
        base_name = os.path.splitext(original_filename)[0]
        translated_filename = f"{base_name}_translated{get_file_extension(file_type)}"
        translated_filename = sanitize_filename(translated_filename)
        output_path = os.path.join(self.output_dir, translated_filename)
        
        if file_type == FileType.PDF:
            return await self._generate_pdf(content, output_path, preserve_formatting)
        elif file_type == FileType.DOCX:
            return await self._generate_docx(content, output_path, preserve_formatting)
        elif file_type == FileType.PPTX:
            return await self._generate_pptx(content, output_path, preserve_formatting)
        else:
            raise ValueError(f"不支持的文件类型: {file_type}")
    
    async def _generate_pdf(self, content: str, output_path: str, preserve_formatting: bool) -> str:
        """生成PDF文件"""
        try:
            from reportlab.lib.pagesizes import letter, A4
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.units import inch
            from reportlab.pdfbase import pdfmetrics
            from reportlab.pdfbase.ttfonts import TTFont
            
            # 注册中文字体（如果需要）
            try:
                pdfmetrics.registerFont(TTFont('SimSun', 'SimSun.ttf'))
                font_name = 'SimSun'
            except:
                font_name = 'Helvetica'  # fallback
            
            doc = SimpleDocTemplate(output_path, pagesize=A4)
            styles = getSampleStyleSheet()
            
            # 创建自定义样式
            custom_style = ParagraphStyle(
                'CustomStyle',
                parent=styles['Normal'],
                fontName=font_name,
                fontSize=12,
                spaceAfter=12,
                encoding='utf-8'
            )
            
            story = []
            
            # 分段处理内容
            paragraphs = content.split('\n\n')
            for para in paragraphs:
                if para.strip():
                    p = Paragraph(para.strip(), custom_style)
                    story.append(p)
                    story.append(Spacer(1, 0.2*inch))
            
            doc.build(story)
            return output_path
        
        except Exception as e:
            raise Exception(f"PDF生成失败: {str(e)}")
    
    async def _generate_docx(self, content: str, output_path: str, preserve_formatting: bool) -> str:
        """生成DOCX文件"""
        try:
            from docx import Document
            from docx.shared import Inches
            
            doc = Document()
            
            # 分段处理内容
            paragraphs = content.split('\n\n')
            for para in paragraphs:
                if para.strip():
                    # 检查是否是表格内容（包含制表符）
                    if '\t' in para:
                        # 处理表格
                        rows = para.split('\n')
                        if len(rows) > 1:
                            table = doc.add_table(rows=len(rows), cols=len(rows[0].split('\t')))
                            for i, row in enumerate(rows):
                                cells = row.split('\t')
                                for j, cell_text in enumerate(cells):
                                    if j < len(table.rows[i].cells):
                                        table.rows[i].cells[j].text = cell_text.strip()
                    else:
                        # 普通段落
                        doc.add_paragraph(para.strip())
            
            doc.save(output_path)
            return output_path
        
        except Exception as e:
            raise Exception(f"DOCX生成失败: {str(e)}")
    
    async def _generate_pptx(self, content: str, output_path: str, preserve_formatting: bool) -> str:
        """生成PPTX文件"""
        try:
            from pptx import Presentation
            from pptx.util import Inches
            
            prs = Presentation()
            
            # 分析内容，按幻灯片分割
            slides_content = content.split('=== 幻灯片')
            
            for slide_content in slides_content:
                if slide_content.strip():
                    # 创建新幻灯片
                    slide_layout = prs.slide_layouts[1]  # 标题和内容布局
                    slide = prs.slides.add_slide(slide_layout)
                    
                    # 分析内容
                    lines = slide_content.strip().split('\n')
                    title = lines[0].replace('===', '').strip() if lines else "翻译内容"
                    
                    # 设置标题
                    if slide.shapes.title:
                        slide.shapes.title.text = title
                    
                    # 设置内容
                    if len(lines) > 1:
                        content_text = '\n'.join(lines[1:]).strip()
                        if slide.placeholders[1]:
                            slide.placeholders[1].text = content_text
            
            # 如果没有幻灯片，创建一个默认的
            if len(prs.slides) == 0:
                slide_layout = prs.slide_layouts[1]
                slide = prs.slides.add_slide(slide_layout)
                slide.shapes.title.text = "翻译内容"
                slide.placeholders[1].text = content
            
            prs.save(output_path)
            return output_path
        
        except Exception as e:
            raise Exception(f"PPTX生成失败: {str(e)}")