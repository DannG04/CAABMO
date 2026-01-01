from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
import os
import shutil
from .. import models, schemas
from ..database import get_db

router = APIRouter(prefix="/about", tags=["About Sections"])

# Directorio donde se guardarán las imágenes
UPLOAD_DIR = "uploads/about"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# --- ENDPOINT PÚBLICO: Obtener secciones activas ---
@router.get("/", response_model=List[schemas.AboutSection])
def get_active_sections(db: Session = Depends(get_db)):
    """
    Obtiene todas las secciones activas ordenadas por el campo 'order'.
    Este endpoint es público para mostrar en la página de Quienes Somos.
    """
    sections = db.query(models.AboutSection).filter(
        models.AboutSection.is_active == True
    ).order_by(models.AboutSection.order).all()
    return sections


# --- ENDPOINT ADMIN: Obtener todas las secciones ---
@router.get("/admin", response_model=List[schemas.AboutSection])
def get_all_sections(db: Session = Depends(get_db)):
    """
    Obtiene todas las secciones (activas e inactivas) para el panel de administración.
    """
    sections = db.query(models.AboutSection).order_by(models.AboutSection.order).all()
    return sections


# --- ENDPOINT: Obtener una sección por ID ---
@router.get("/{section_id}", response_model=schemas.AboutSection)
def get_section(section_id: int, db: Session = Depends(get_db)):
    """
    Obtiene una sección específica por su ID.
    """
    section = db.query(models.AboutSection).filter(models.AboutSection.id == section_id).first()
    if not section:
        raise HTTPException(status_code=404, detail="Sección no encontrada")
    return section


# --- ENDPOINT: Crear nueva sección ---
@router.post("/", response_model=schemas.AboutSection, status_code=status.HTTP_201_CREATED)
def create_section(section: schemas.AboutSectionCreate, db: Session = Depends(get_db)):
    """
    Crea una nueva sección de Quienes Somos.
    """
    new_section = models.AboutSection(
        title=section.title,
        content=section.content,
        order=section.order,
        is_active=section.is_active
    )
    db.add(new_section)
    db.commit()
    db.refresh(new_section)
    return new_section


# --- ENDPOINT: Actualizar sección ---
@router.put("/{section_id}", response_model=schemas.AboutSection)
def update_section(
    section_id: int,
    section_update: schemas.AboutSectionUpdate,
    db: Session = Depends(get_db)
):
    """
    Actualiza una sección existente.
    """
    section = db.query(models.AboutSection).filter(models.AboutSection.id == section_id).first()
    if not section:
        raise HTTPException(status_code=404, detail="Sección no encontrada")
    
    # Actualizar solo los campos proporcionados
    if section_update.title is not None:
        section.title = section_update.title
    if section_update.content is not None:
        section.content = section_update.content
    if section_update.image_url is not None:
        section.image_url = section_update.image_url
    if section_update.order is not None:
        section.order = section_update.order
    if section_update.is_active is not None:
        section.is_active = section_update.is_active
    
    db.commit()
    db.refresh(section)
    return section


# --- ENDPOINT: Eliminar sección ---
@router.delete("/{section_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_section(section_id: int, db: Session = Depends(get_db)):
    """
    Elimina una sección de Quienes Somos.
    """
    section = db.query(models.AboutSection).filter(models.AboutSection.id == section_id).first()
    if not section:
        raise HTTPException(status_code=404, detail="Sección no encontrada")
    
    # Eliminar la imagen si existe
    if section.image_url:
        image_path = section.image_url.replace("/", "\\")
        if os.path.exists(image_path):
            os.remove(image_path)
    
    db.delete(section)
    db.commit()
    return None


# --- ENDPOINT: Subir imagen para una sección ---
@router.post("/{section_id}/upload-image")
def upload_section_image(
    section_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Sube una imagen para una sección específica.
    """
    section = db.query(models.AboutSection).filter(models.AboutSection.id == section_id).first()
    if not section:
        raise HTTPException(status_code=404, detail="Sección no encontrada")
    
    # Validar tipo de archivo
    allowed_extensions = [".jpg", ".jpeg", ".png", ".gif"]
    file_ext = os.path.splitext(file.filename)[1].lower()
    if file_ext not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Formato de archivo no permitido. Usa JPG, PNG o GIF."
        )
    
    # Eliminar imagen anterior si existe
    if section.image_url:
        old_image_path = section.image_url.replace("/", "\\")
        if os.path.exists(old_image_path):
            os.remove(old_image_path)
    
    # Generar nombre único para la imagen
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"section_{section_id}_{timestamp}{file_ext}"
    file_path = os.path.join(UPLOAD_DIR, filename)
    
    # Guardar el archivo
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Actualizar la URL de la imagen en la base de datos
    section.image_url = file_path.replace("\\", "/")
    db.commit()
    db.refresh(section)
    
    return {
        "message": "Imagen subida exitosamente",
        "image_url": section.image_url
    }
