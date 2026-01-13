"""
Download endpoints for contract files
"""

import os
from fastapi import APIRouter, HTTPException, status
from fastapi.responses import FileResponse
from app.core.config import settings

router = APIRouter(prefix="/downloads", tags=["Downloads"])


@router.get("/contracts/{filename}")
def download_contract_file(filename: str):
    """
    Download contract file (PDF or DOCX)
    
    Args:
        filename: Tên file (VD: "001-2024-HD-TD.pdf")
        
    Returns:
        File download
    """
    # Security: Only allow alphanumeric, dash, dot
    if not all(c.isalnum() or c in ['-', '.', '_'] for c in filename):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid filename"
        )
    
    # Build file path
    file_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
        'storage',
        'contracts',
        filename
    )
    
    # Check if file exists
    if not os.path.exists(file_path):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="File not found"
        )
    
    # Determine media type
    if filename.endswith('.pdf'):
        media_type = 'application/pdf'
    elif filename.endswith('.docx'):
        media_type = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
    else:
        media_type = 'application/octet-stream'
    
    return FileResponse(
        path=file_path,
        media_type=media_type,
        filename=filename
    )

