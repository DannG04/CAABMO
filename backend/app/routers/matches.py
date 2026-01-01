from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select, update
from typing import List
from .. import models, schemas
from ..database import get_db

router = APIRouter(
    prefix="/matches",
    tags=["matches"]
)

@router.get("/", response_model=List[schemas.Match])
def get_matches(week_id: int = None, day: str = None, db: Session = Depends(get_db)):
    """
    Obtener todos los partidos, opcionalmente filtrados por semana o día
    """
    query = db.query(models.Match)
    
    if week_id:
        query = query.filter(models.Match.week_id == week_id)
    if day:
        query = query.filter(models.Match.day == day)
    
    matches = query.all()
    
    # Agregar información de estado de confirmación
    result = []
    for match in matches:
        match_dict = {
            "id": match.id,
            "week_id": match.week_id,
            "day": match.day,
            "game_title": match.game_title,
            "entry_time": match.entry_time,
            "exit_time": match.exit_time,
            "shirt_color": match.shirt_color,
            "assigned_referees": []
        }
        
        # Obtener estado de cada árbitro
        for referee in match.assigned_referees:
            stmt = select(models.match_assignments).where(
                models.match_assignments.c.match_id == match.id,
                models.match_assignments.c.user_id == referee.id
            )
            assignment = db.execute(stmt).first()
            
            match_dict["assigned_referees"].append({
                "id": referee.id,
                "full_name": referee.full_name,
                "status": assignment.status if assignment else "pending"
            })
        
        result.append(match_dict)
    
    return result

@router.get("/{match_id}", response_model=schemas.Match)
def get_match(match_id: int, db: Session = Depends(get_db)):
    """
    Obtener un partido específico
    """
    match = db.query(models.Match).filter(models.Match.id == match_id).first()
    if not match:
        raise HTTPException(status_code=404, detail="Partido no encontrado")
    
    # Construir respuesta con estado de confirmación
    match_dict = {
        "id": match.id,
        "week_id": match.week_id,
        "day": match.day,
        "game_title": match.game_title,
        "entry_time": match.entry_time,
        "exit_time": match.exit_time,
        "shirt_color": match.shirt_color,
        "assigned_referees": []
    }
    
    for referee in match.assigned_referees:
        stmt = select(models.match_assignments).where(
            models.match_assignments.c.match_id == match.id,
            models.match_assignments.c.user_id == referee.id
        )
        assignment = db.execute(stmt).first()
        
        match_dict["assigned_referees"].append({
            "id": referee.id,
            "full_name": referee.full_name,
            "status": assignment.status if assignment else "pending"
        })
    
    return match_dict

@router.post("/", response_model=schemas.Match, status_code=status.HTTP_201_CREATED)
def create_match(match: schemas.MatchCreate, db: Session = Depends(get_db)):
    """
    Crear un nuevo partido
    """
    # Verificar que la semana existe
    week = db.query(models.Week).filter(models.Week.id == match.week_id).first()
    if not week:
        raise HTTPException(status_code=404, detail="Semana no encontrada")
    
    # Crear el partido
    db_match = models.Match(
        week_id=match.week_id,
        day=match.day,
        game_title=match.game_title,
        entry_time=match.entry_time,
        exit_time=match.exit_time,
        shirt_color=match.shirt_color
    )
    
    # Asignar árbitros si se proporcionaron
    if match.referee_ids:
        referees = db.query(models.User).filter(models.User.id.in_(match.referee_ids)).all()
        db_match.assigned_referees = referees
    
    db.add(db_match)
    db.commit()
    db.refresh(db_match)
    
    return db_match

@router.put("/{match_id}", response_model=schemas.Match)
def update_match(match_id: int, match_update: schemas.MatchUpdate, db: Session = Depends(get_db)):
    """
    Actualizar un partido existente
    """
    db_match = db.query(models.Match).filter(models.Match.id == match_id).first()
    if not db_match:
        raise HTTPException(status_code=404, detail="Partido no encontrado")
    
    # Actualizar campos si se proporcionaron
    if match_update.week_id is not None:
        week = db.query(models.Week).filter(models.Week.id == match_update.week_id).first()
        if not week:
            raise HTTPException(status_code=404, detail="Semana no encontrada")
        db_match.week_id = match_update.week_id
    
    if match_update.day is not None:
        db_match.day = match_update.day
    if match_update.game_title is not None:
        db_match.game_title = match_update.game_title
    if match_update.entry_time is not None:
        db_match.entry_time = match_update.entry_time
    if match_update.exit_time is not None:
        db_match.exit_time = match_update.exit_time
    if match_update.shirt_color is not None:
        db_match.shirt_color = match_update.shirt_color
    
    # Actualizar árbitros asignados
    if match_update.referee_ids is not None:
        referees = db.query(models.User).filter(models.User.id.in_(match_update.referee_ids)).all()
        db_match.assigned_referees = referees
    
    db.commit()
    db.refresh(db_match)
    
    return db_match

@router.delete("/{match_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_match(match_id: int, db: Session = Depends(get_db)):
    """
    Eliminar un partido
    """
    db_match = db.query(models.Match).filter(models.Match.id == match_id).first()
    if not db_match:
        raise HTTPException(status_code=404, detail="Partido no encontrado")
    
    db.delete(db_match)
    db.commit()
    
    return None

@router.get("/referee/{user_id}", response_model=List[schemas.Match])
def get_referee_matches(user_id: int, db: Session = Depends(get_db)):
    """
    Obtener todos los partidos asignados a un árbitro específico
    """
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    return user.matches
# --- ENDPOINTS DE CONFIRMACIÓN ---

@router.put("/{match_id}/confirm")
def confirm_match(match_id: int, user_id: int, db: Session = Depends(get_db)):
    """
    Confirmar asistencia de un árbitro a un partido
    """
    # Verificar que el partido existe
    match = db.query(models.Match).filter(models.Match.id == match_id).first()
    if not match:
        raise HTTPException(status_code=404, detail="Partido no encontrado")
    
    # Verificar que el árbitro está asignado
    stmt = select(models.match_assignments).where(
        models.match_assignments.c.match_id == match_id,
        models.match_assignments.c.user_id == user_id
    )
    result = db.execute(stmt).first()
    
    if not result:
        raise HTTPException(
            status_code=404, 
            detail="No estás asignado a este partido"
        )
    
    # Actualizar estado
    stmt = update(models.match_assignments).where(
        models.match_assignments.c.match_id == match_id,
        models.match_assignments.c.user_id == user_id
    ).values(status="confirmed")
    
    db.execute(stmt)
    db.commit()
    
    return {"message": "Asistencia confirmada", "status": "confirmed"}

@router.put("/{match_id}/reject")
def reject_match(match_id: int, user_id: int, db: Session = Depends(get_db)):
    """
    Rechazar asignación de un árbitro a un partido
    """
    # Verificar que el partido existe
    match = db.query(models.Match).filter(models.Match.id == match_id).first()
    if not match:
        raise HTTPException(status_code=404, detail="Partido no encontrado")
    
    # Verificar que el árbitro está asignado
    stmt = select(models.match_assignments).where(
        models.match_assignments.c.match_id == match_id,
        models.match_assignments.c.user_id == user_id
    )
    result = db.execute(stmt).first()
    
    if not result:
        raise HTTPException(
            status_code=404, 
            detail="No estás asignado a este partido"
        )
    
    # Actualizar estado
    stmt = update(models.match_assignments).where(
        models.match_assignments.c.match_id == match_id,
        models.match_assignments.c.user_id == user_id
    ).values(status="rejected")
    
    db.execute(stmt)
    db.commit()
    
    return {"message": "Asignación rechazada", "status": "rejected"}

@router.get("/pending/{user_id}", response_model=List[schemas.Match])
def get_pending_matches(user_id: int, db: Session = Depends(get_db)):
    """
    Obtener partidos pendientes de confirmación para un árbitro
    """
    # Obtener IDs de partidos con estado pending para este usuario
    stmt = select(models.match_assignments.c.match_id).where(
        models.match_assignments.c.user_id == user_id,
        models.match_assignments.c.status == "pending"
    )
    result = db.execute(stmt).all()
    match_ids = [row[0] for row in result]
    
    # Obtener los partidos
    matches = db.query(models.Match).filter(models.Match.id.in_(match_ids)).all()
    return matches