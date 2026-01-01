from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas
from ..database import get_db

router = APIRouter(
    prefix="/weeks",
    tags=["weeks"]
)

@router.get("/", response_model=List[schemas.Week])
def get_weeks(db: Session = Depends(get_db)):
    """
    Obtener todas las semanas
    """
    weeks = db.query(models.Week).all()
    return weeks

@router.get("/current", response_model=schemas.Week)
def get_current_week(db: Session = Depends(get_db)):
    """
    Obtener la semana actual/activa
    """
    week = db.query(models.Week).filter(models.Week.is_current == True).first()
    if not week:
        raise HTTPException(status_code=404, detail="No hay semana activa")
    return week

@router.get("/{week_id}", response_model=schemas.Week)
def get_week(week_id: int, db: Session = Depends(get_db)):
    """
    Obtener una semana específica
    """
    week = db.query(models.Week).filter(models.Week.id == week_id).first()
    if not week:
        raise HTTPException(status_code=404, detail="Semana no encontrada")
    return week

@router.post("/", response_model=schemas.Week, status_code=status.HTTP_201_CREATED)
def create_week(week: schemas.WeekCreate, db: Session = Depends(get_db)):
    """
    Crear una nueva semana
    """
    # Si esta semana se marca como actual, desmarcar las otras
    if week.is_current:
        db.query(models.Week).update({"is_current": False})
    
    db_week = models.Week(
        description=week.description,
        is_current=week.is_current
    )
    
    db.add(db_week)
    db.commit()
    db.refresh(db_week)
    
    return db_week

@router.put("/{week_id}", response_model=schemas.Week)
def update_week(week_id: int, week_update: schemas.WeekCreate, db: Session = Depends(get_db)):
    """
    Actualizar una semana
    """
    db_week = db.query(models.Week).filter(models.Week.id == week_id).first()
    if not db_week:
        raise HTTPException(status_code=404, detail="Semana no encontrada")
    
    # Si se marca como actual, desmarcar las otras
    if week_update.is_current:
        db.query(models.Week).filter(models.Week.id != week_id).update({"is_current": False})
    
    db_week.description = week_update.description
    db_week.is_current = week_update.is_current
    
    db.commit()
    db.refresh(db_week)
    
    return db_week

@router.delete("/{week_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_week(week_id: int, db: Session = Depends(get_db)):
    """
    Eliminar una semana (también eliminará todos sus partidos en cascada)
    """
    db_week = db.query(models.Week).filter(models.Week.id == week_id).first()
    if not db_week:
        raise HTTPException(status_code=404, detail="Semana no encontrada")
    
    db.delete(db_week)
    db.commit()
    
    return None
