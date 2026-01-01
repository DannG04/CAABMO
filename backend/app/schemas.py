from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# --- SCHEMAS DE USUARIOS ---
class UserBase(BaseModel):
    full_name: str
    username: str
    role: str = "arbitro"
    is_active: bool = True

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    username: Optional[str] = None
    password: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None
    phone: Optional[str] = None
    address: Optional[str] = None

class UserProfileUpdate(BaseModel):
    full_name: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None

class PasswordChange(BaseModel):
    current_password: str
    new_password: str

class User(UserBase):
    id: int
    phone: Optional[str] = None
    address: Optional[str] = None
    profile_image: Optional[str] = None

    class Config:
        from_attributes = True

# --- SCHEMAS DE LOGIN ---
class LoginRequest(BaseModel):
    username: str
    password: str

class LoginResponse(BaseModel):
    message: str
    user: User
    token: Optional[str] = None

# --- SCHEMAS DE SEMANAS ---
class WeekBase(BaseModel):
    description: str
    is_current: bool = False

class WeekCreate(WeekBase):
    pass

class Week(WeekBase):
    id: int

    class Config:
        from_attributes = True

# --- SCHEMAS DE PARTIDOS ---
class MatchBase(BaseModel):
    week_id: int
    day: str
    game_title: str
    entry_time: Optional[str] = None
    exit_time: Optional[str] = None
    shirt_color: Optional[str] = None

class MatchCreate(MatchBase):
    referee_ids: List[int] = []

class MatchUpdate(BaseModel):
    week_id: Optional[int] = None
    day: Optional[str] = None
    game_title: Optional[str] = None
    entry_time: Optional[str] = None
    exit_time: Optional[str] = None
    shirt_color: Optional[str] = None
    referee_ids: Optional[List[int]] = None

class RefereeAssignment(BaseModel):
    id: int
    full_name: str
    status: str = "pending"

class Match(MatchBase):
    id: int
    assigned_referees: List[RefereeAssignment] = []

    class Config:
        from_attributes = True

class MatchConfirmation(BaseModel):
    status: str  # 'confirmed' or 'rejected'

# --- SCHEMAS DE RECURSOS (PDFs) ---
class ResourceBase(BaseModel):
    title: str
    type: str  # 'reglamento' o 'documento'

class ResourceCreate(ResourceBase):
    file_url: str

class Resource(ResourceBase):
    id: int
    file_url: str

    class Config:
        from_attributes = True

# --- SCHEMAS DE INFORMACIÓN "QUIENES SOMOS" ---
class AboutInfo(BaseModel):
    mision: str
    vision: str
    additional_sections: Optional[List[dict]] = []


# --- SCHEMAS DE SECCIONES QUIENES SOMOS ---
class AboutSectionBase(BaseModel):
    title: str
    content: str
    order: int = 0
    is_active: bool = True

class AboutSectionCreate(AboutSectionBase):
    pass

class AboutSectionUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    image_url: Optional[str] = None
    order: Optional[int] = None
    is_active: Optional[bool] = None

class AboutSection(AboutSectionBase):
    id: int
    image_url: Optional[str] = None

    class Config:
        from_attributes = True
