import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Obtenemos la URL de la base de datos
SQLALCHEMY_DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql://postgres:root@localhost:5432/caabmo_db"
)

# 2. Creamos el "Motor" (Engine)
# Es el encargado de gestionar la comunicación técnica con Postgres
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# 3. Creamos una fábrica de sesiones (SessionLocal)
# Cada vez que alguien entre a tu app, se le asignará una "sesión" de DB
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Definimos la Clase Base
# Todos tus modelos (User, Match, etc.) heredarán de esta clase
Base = declarative_base()

# 5. Dependencia para FastAPI
# Esta función permite abrir una conexión y cerrarla automáticamente al terminar
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()