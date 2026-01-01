from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from .database import engine
from . import models
from .routers import auth, users, weeks, matches, resources, about
import os

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CAABMO API",
    description="API para la gestión de árbitros de baloncesto",
    version="1.0.0"
)

# Configuración de CORS para que Vue pueda conectar
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173","http://127.0.0.1:5173"], # Puerto de Vite
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Montar directorio de archivos estáticos
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

# Incluir routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(weeks.router)
app.include_router(matches.router)
app.include_router(resources.router)
app.include_router(about.router)

@app.get("/")
def read_root():
    return {
        "message": "Bienvenido a la API de CAABMO",
        "version": "1.0.0",
        "endpoints": {
            "auth": "/auth",
            "users": "/users",
            "weeks": "/weeks",
            "matches": "/matches",
            "resources": "/resources",
            "about": "/about"
        }
    }

@app.get("/status")
def get_status():
    return {"status": "Conectado correctamente"}
