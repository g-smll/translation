from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from typing import List

from ..services.file_service import FileService
from ..models.file import FileInfo

router = APIRouter(prefix="/api/upload", tags=["文件上传"])

# 依赖注入
def get_file_service() -> FileService:
    return FileService()

@router.post("/", response_model=FileInfo)
async def upload_file(
    file: UploadFile = File(...),
    file_service: FileService = Depends(get_file_service)
):
    """上传单个文件"""
    try:
        file_info = await file_service.upload_file(file)
        return file_info
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/batch", response_model=List[FileInfo])
async def upload_files(
    files: List[UploadFile] = File(...),
    file_service: FileService = Depends(get_file_service)
):
    """批量上传文件"""
    if len(files) > 10:  # 限制批量上传数量
        raise HTTPException(status_code=400, detail="批量上传文件数量不能超过10个")
    
    uploaded_files = []
    errors = []
    
    for file in files:
        try:
            file_info = await file_service.upload_file(file)
            uploaded_files.append(file_info)
        except Exception as e:
            errors.append(f"{file.filename}: {str(e)}")
    
    if errors and not uploaded_files:
        raise HTTPException(status_code=400, detail=f"所有文件上传失败: {'; '.join(errors)}")
    
    return uploaded_files

@router.get("/info/{file_id}", response_model=FileInfo)
async def get_file_info(
    file_id: str,
    file_service: FileService = Depends(get_file_service)
):
    """获取文件信息"""
    file_info = file_service.get_file_info(file_id)
    if not file_info:
        raise HTTPException(status_code=404, detail="文件不存在")
    return file_info

@router.delete("/{file_id}")
async def delete_file(
    file_id: str,
    file_service: FileService = Depends(get_file_service)
):
    """删除文件"""
    success = file_service.delete_file(file_id)
    if not success:
        raise HTTPException(status_code=404, detail="文件不存在或删除失败")
    return {"message": "文件删除成功"}