# CAABMO API - Backend

API REST para la gestión de árbitros de baloncesto de la Comisión de Árbitros de Baloncesto de Monterrey.

## 🚀 Tecnologías

- **FastAPI** - Framework web moderno y rápido
- **PostgreSQL** - Base de datos relacional
- **SQLAlchemy** - ORM para Python
- **Bcrypt** - Encriptación de contraseñas
- **Uvicorn** - Servidor ASGI

## 📋 Requisitos

- Python 3.9+
- PostgreSQL 12+
- Virtualenv (recomendado)

## 🔧 Instalación

1. Crear y activar entorno virtual:
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
```

2. Instalar dependencias:
```bash
pip install -r requirements.txt
```

3. Configurar variables de entorno:
```bash
# Crear archivo .env en la raíz del proyecto backend
DATABASE_URL=postgresql://postgres:root@localhost:5432/caabmo_db
```

4. Inicializar la base de datos:
```bash
python init_db.py
```

5. Iniciar el servidor:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 📚 Endpoints de la API

### Autenticación (`/auth`)

#### POST `/auth/login`
Autenticar usuario y obtener token.

**Body:**
```json
{
  "username": "admin",
  "password": "admin123"
}
```

**Response:**
```json
{
  "message": "Login exitoso",
  "user": {
    "id": 1,
    "full_name": "Alejandro Jarillo",
    "username": "admin",
    "role": "admin",
    "is_active": true
  },
  "token": "dummy_token_123"
}
```

#### POST `/auth/register`
Registrar nuevo usuario (solo admins).

### Usuarios (`/users`)

#### GET `/users`
Obtener lista de todos los usuarios.

#### GET `/users/{user_id}`
Obtener un usuario específico.

#### POST `/users`
Crear nuevo usuario.

**Body:**
```json
{
  "full_name": "Juan Pérez",
  "username": "juan.perez",
  "password": "password123",
  "role": "arbitro",
  "is_active": true
}
```

#### PUT `/users/{user_id}`
Actualizar usuario existente.

#### DELETE `/users/{user_id}`
Eliminar usuario.

#### GET `/users/role/{role}`
Obtener usuarios por rol (admin o arbitro).

### Semanas (`/weeks`)

#### GET `/weeks`
Obtener todas las semanas.

#### GET `/weeks/current`
Obtener la semana actual/activa.

#### GET `/weeks/{week_id}`
Obtener una semana específica.

#### POST `/weeks`
Crear nueva semana.

**Body:**
```json
{
  "description": "Semana del 29 de Sep al 05 de Oct",
  "is_current": true
}
```

#### PUT `/weeks/{week_id}`
Actualizar semana.

#### DELETE `/weeks/{week_id}`
Eliminar semana (y sus partidos en cascada).

### Partidos (`/matches`)

#### GET `/matches`
Obtener todos los partidos.

**Query params opcionales:**
- `week_id`: Filtrar por semana
- `day`: Filtrar por día (Viernes, Sábado, Domingo)

#### GET `/matches/{match_id}`
Obtener un partido específico.

#### POST `/matches`
Crear nuevo partido.

**Body:**
```json
{
  "week_id": 1,
  "day": "Viernes",
  "game_title": "Final libre varonil",
  "entry_time": "18:00",
  "exit_time": "20:00",
  "shirt_color": "Gris",
  "referee_ids": [1, 2]
}
```

#### PUT `/matches/{match_id}`
Actualizar partido existente.

#### DELETE `/matches/{match_id}`
Eliminar partido.

#### GET `/matches/referee/{user_id}`
Obtener todos los partidos asignados a un árbitro.

### Recursos (`/resources`)

#### GET `/resources`
Obtener todos los recursos.

**Query params opcionales:**
- `resource_type`: Filtrar por tipo (reglamento o documento)

#### GET `/resources/{resource_id}`
Obtener un recurso específico.

#### POST `/resources/upload`
Subir nuevo recurso (PDF o documento).

**Form Data:**
- `title`: Título del documento
- `resource_type`: Tipo (reglamento o documento)
- `file`: Archivo PDF/DOC/DOCX

#### PUT `/resources/{resource_id}`
Reemplazar archivo de un recurso existente.

**Form Data:**
- `file`: Nuevo archivo PDF/DOC/DOCX

#### DELETE `/resources/{resource_id}`
Eliminar recurso y su archivo.

## 🗄️ Estructura de la Base de Datos

### Tabla: `users`
- `id` (PK)
- `full_name`
- `username` (unique)
- `password_hash`
- `role` (admin o arbitro)
- `is_active`

### Tabla: `weeks`
- `id` (PK)
- `description`
- `is_current`

### Tabla: `matches`
- `id` (PK)
- `week_id` (FK)
- `day`
- `game_title`
- `entry_time`
- `exit_time`
- `shirt_color`

### Tabla: `match_assignments` (relación many-to-many)
- `match_id` (FK)
- `user_id` (FK)

### Tabla: `resources`
- `id` (PK)
- `title`
- `file_url`
- `type` (reglamento o documento)

## 🔐 Credenciales de Prueba

### Administrador
- **Usuario:** admin
- **Contraseña:** admin123

### Árbitro
- **Usuario:** juan.lopez
- **Contraseña:** arbitro123

## 📖 Documentación Interactiva

Una vez iniciado el servidor, accede a:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## 🛠️ Desarrollo

Para agregar nuevos endpoints:

1. Crear schemas en `app/schemas.py`
2. Crear modelos en `app/models.py`
3. Crear router en `app/routers/`
4. Registrar router en `app/main.py`

## 📝 Notas

- Los archivos subidos se guardan en la carpeta `uploads/`
- Las contraseñas se encriptan con bcrypt
- CORS está configurado para http://localhost:5173 (Vite)
