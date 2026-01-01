from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List, Optional
from .. import models, schemas
from ..database import get_db
import bcrypt
import os
import shutil
from datetime import datetime

router = APIRouter(
    prefix="/users",
    tags=["users"]
)

UPLOAD_DIR = "uploads/profiles"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def get_password_hash(password: str) -> str:
    """Hash a password using bcrypt"""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against a hash"""
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

@router.get("/", response_model=List[schemas.User])
def get_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Obtener lista de todos los usuarios
    """
    users = db.query(models.User).offset(skip).limit(limit).all()
    return users

@router.get("/{user_id}", response_model=schemas.User)
def get_user(user_id: int, db: Session = Depends(get_db)):
    """
    Obtener un usuario específico por ID
    """
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return user

@router.post("/", response_model=schemas.User, status_code=status.HTTP_201_CREATED)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    """
    Crear un nuevo usuario
    """
    # Verificar si el username ya existe
    existing_user = db.query(models.User).filter(models.User.username == user.username).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El nombre de usuario ya existe"
        )
    
    # Crear el nuevo usuario
    hashed_password = get_password_hash(user.password)
    db_user = models.User(
        full_name=user.full_name,
        username=user.username,
        password_hash=hashed_password,
        role=user.role,
        is_active=user.is_active
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user

@router.put("/{user_id}", response_model=schemas.User)
def update_user(user_id: int, user_update: schemas.UserUpdate, db: Session = Depends(get_db)):
    """
    Actualizar un usuario existente
    """
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    # Actualizar solo los campos proporcionados
    if user_update.full_name is not None:
        db_user.full_name = user_update.full_name
    if user_update.username is not None:
        # Verificar que el nuevo username no exista
        existing = db.query(models.User).filter(
            models.User.username == user_update.username,
            models.User.id != user_id
        ).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El nombre de usuario ya existe"
            )
        db_user.username = user_update.username
    if user_update.password is not None:
        db_user.password_hash = get_password_hash(user_update.password)
    if user_update.role is not None:
        db_user.role = user_update.role
    if user_update.is_active is not None:
        db_user.is_active = user_update.is_active
    if user_update.phone is not None:
        db_user.phone = user_update.phone
    if user_update.address is not None:
        db_user.address = user_update.address
    
    db.commit()
    db.refresh(db_user)
    
    return db_user

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    """
    Eliminar un usuario
    """
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    db.delete(db_user)
    db.commit()
    
    return None

@router.get("/role/{role}", response_model=List[schemas.User])
def get_users_by_role(role: str, db: Session = Depends(get_db)):
    """
    Obtener usuarios por rol (admin o arbitro)
    """
    users = db.query(models.User).filter(models.User.role == role).all()
    return users
# --- ENDPOINTS DE PERFIL ---

@router.get("/me/profile", response_model=schemas.User)
def get_my_profile(user_id: int, db: Session = Depends(get_db)):
    """
    Obtener perfil del usuario actual (pasar user_id desde auth)
    """
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return user

@router.put("/me/profile", response_model=schemas.User)
def update_my_profile(
    user_id: int,
    profile: schemas.UserProfileUpdate,
    db: Session = Depends(get_db)
):
    """
    Actualizar perfil del usuario actual
    """
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    if profile.full_name is not None:
        user.full_name = profile.full_name
    if profile.phone is not None:
        user.phone = profile.phone
    if profile.address is not None:
        user.address = profile.address
    
    db.commit()
    db.refresh(user)
    return user

@router.put("/me/password")
def change_my_password(
    user_id: int,
    password_change: schemas.PasswordChange,
    db: Session = Depends(get_db)
):
    """
    Cambiar contraseña del usuario actual
    """
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    # Verificar contraseña actual
    if not verify_password(password_change.current_password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Contraseña actual incorrecta"
        )
    
    # Actualizar contraseña
    user.password_hash = get_password_hash(password_change.new_password)
    db.commit()
    
    return {"message": "Contraseña actualizada correctamente"}

@router.post("/me/upload-photo")
def upload_profile_photo(
    user_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Subir foto de perfil del usuario
    """
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    # Validar tipo de archivo
    allowed_types = ["image/jpeg", "image/png", "image/jpg"]
    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Solo se permiten archivos JPG y PNG"
        )
    
    # Generar nombre único
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_extension = file.filename.split(".")[-1]
    filename = f"user_{user_id}_{timestamp}.{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, filename)
    
    # Guardar archivo
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Actualizar usuario
    user.profile_image = f"/uploads/profiles/{filename}"
    db.commit()
    db.refresh(user)
    
    return {"profile_image": user.profile_image}