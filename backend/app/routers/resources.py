from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas
from ..database import get_db
import os
import shutil
from datetime import datetime

router = APIRouter(
    prefix="/resources",
    tags=["resources"]
)

# Directorio donde se guardarán los archivos
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.get("/", response_model=List[schemas.Resource])
def get_resources(resource_type: str = None, db: Session = Depends(get_db)):
    """
    Obtener todos los recursos, opcionalmente filtrados por tipo
    """
    query = db.query(models.Resource)
    
    if resource_type:
        query = query.filter(models.Resource.type == resource_type)
    
    resources = query.all()
    return resources

@router.get("/{resource_id}", response_model=schemas.Resource)
def get_resource(resource_id: int, db: Session = Depends(get_db)):
    """
    Obtener un recurso específico
    """
    resource = db.query(models.Resource).filter(models.Resource.id == resource_id).first()
    if not resource:
        raise HTTPException(status_code=404, detail="Recurso no encontrado")
    return resource

@router.post("/upload", response_model=schemas.Resource, status_code=status.HTTP_201_CREATED)
async def upload_resource(
    title: str = Form(...),
    resource_type: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Subir un nuevo recurso (PDF o documento)
    """
    # Validar tipo de archivo
    allowed_extensions = [".pdf", ".doc", ".docx"]
    file_ext = os.path.splitext(file.filename)[1].lower()
    if file_ext not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail=f"Tipo de archivo no permitido. Solo: {', '.join(allowed_extensions)}"
        )
    
    # Generar nombre único para el archivo
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_filename = f"{timestamp}_{file.filename}"
    file_path = os.path.join(UPLOAD_DIR, safe_filename)
    
    # Guardar el archivo
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al guardar archivo: {str(e)}")
    
    # Crear registro en la base de datos
    db_resource = models.Resource(
        title=title,
        file_url=file_path,
        type=resource_type
    )
    
    db.add(db_resource)
    db.commit()
    db.refresh(db_resource)
    
    return db_resource

@router.put("/{resource_id}", response_model=schemas.Resource)
async def replace_resource(
    resource_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Reemplazar el archivo de un recurso existente
    """
    db_resource = db.query(models.Resource).filter(models.Resource.id == resource_id).first()
    if not db_resource:
        raise HTTPException(status_code=404, detail="Recurso no encontrado")
    
    # Validar tipo de archivo
    allowed_extensions = [".pdf", ".doc", ".docx"]
    file_ext = os.path.splitext(file.filename)[1].lower()
    if file_ext not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail=f"Tipo de archivo no permitido. Solo: {', '.join(allowed_extensions)}"
        )
    
    # Eliminar archivo antiguo si existe
    if os.path.exists(db_resource.file_url):
        try:
            os.remove(db_resource.file_url)
        except Exception:
            pass
    
    # Generar nombre único para el nuevo archivo
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_filename = f"{timestamp}_{file.filename}"
    file_path = os.path.join(UPLOAD_DIR, safe_filename)
    
    # Guardar el nuevo archivo
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al guardar archivo: {str(e)}")
    
    # Actualizar registro en la base de datos
    db_resource.file_url = file_path
    
    db.commit()
    db.refresh(db_resource)
    
    return db_resource

@router.delete("/{resource_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_resource(resource_id: int, db: Session = Depends(get_db)):
    """
    Eliminar un recurso y su archivo asociado
    """
    db_resource = db.query(models.Resource).filter(models.Resource.id == resource_id).first()
    if not db_resource:
        raise HTTPException(status_code=404, detail="Recurso no encontrado")
    
    # Eliminar el archivo físico si existe
    if os.path.exists(db_resource.file_url):
        try:
            os.remove(db_resource.file_url)
        except Exception:
            pass
    
    db.delete(db_resource)
    db.commit()
    
    return None
