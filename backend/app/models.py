from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Table, Enum
from sqlalchemy.orm import relationship
from .database import Base
import enum

# --- ENUM PARA ESTADOS DE CONFIRMACIÓN ---
class ConfirmationStatus(str, enum.Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    REJECTED = "rejected"

# --- TABLA INTERMEDIA (Muchos a Muchos) ---
# Un partido tiene varios árbitros, y un árbitro puede pitar varios partidos.
match_assignments = Table(
    "match_assignments",
    Base.metadata,
    Column("match_id", Integer, ForeignKey("matches.id"), primary_key=True),
    Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
    Column("status", String, default="pending"),  # Estado de confirmación
)

# --- MODELO DE USUARIOS ---
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    username = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(String, default="arbitro")  # 'admin' o 'arbitro'
    is_active = Column(Boolean, default=True)
    
    # Nuevos campos para perfil
    phone = Column(String, nullable=True)
    address = Column(String, nullable=True)
    profile_image = Column(String, nullable=True)

    # Relación para saber en qué partidos participa este árbitro
    matches = relationship("Match", secondary=match_assignments, back_populates="assigned_referees")


# --- MODELO DE SEMANAS (JORNADAS) ---
class Week(Base):
    __tablename__ = "weeks"

    id = Column(Integer, primary_key=True, index=True)
    description = Column(String, nullable=False) # Ej: "Semana 29 Sep - 05 Oct"
    is_current = Column(Boolean, default=False)

    # Una semana tiene muchos partidos
    matches = relationship("Match", back_populates="week", cascade="all, delete-orphan")


# --- MODELO DE PARTIDOS ---
class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)
    week_id = Column(Integer, ForeignKey("weeks.id"))
    day = Column(String, nullable=False)         # Viernes, Sábado, Domingo
    game_title = Column(String, nullable=False)  # Ej: "Final Juvenil Varonil"
    entry_time = Column(String)                  # Hora de entrada (ej: "18:00")
    exit_time = Column(String)                   # Hora de salida
    shirt_color = Column(String)                 # Ej: "Gris" o "Negra"

    # Relaciones
    week = relationship("Week", back_populates="matches")
    assigned_referees = relationship("User", secondary=match_assignments, back_populates="matches")


# --- MODELO DE RECURSOS (PDFs) ---
class Resource(Base):
    __tablename__ = "resources"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)       # Ej: "Reglamento FIBA 2025"
    file_url = Column(String, nullable=False)    # Ruta donde se guarda el PDF
    type = Column(String)                        # 'reglamento' o 'documento'


# --- MODELO DE SECCIONES QUIENES SOMOS ---
class AboutSection(Base):
    __tablename__ = "about_sections"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)        # Título de la sección
    content = Column(String, nullable=False)      # Contenido/descripción
    image_url = Column(String, nullable=True)     # URL de la imagen
    order = Column(Integer, default=0)            # Orden de visualización
    is_active = Column(Boolean, default=True)     # Si está activa o no