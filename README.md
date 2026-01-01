# CAABMO - Sistema de Gestión de Árbitros y Anotadores

**Cuerpo de Árbitros y Anotadores de Baloncesto de Miahuatlán, Oaxaca**

Sistema web completo para la gestión y administración de árbitros y anotadores de baloncesto, incluyendo asignación de partidos, confirmación de disponibilidad, gestión de recursos y portal público informativo.

---

## 🏀 Descripción del Proyecto

CAABMO es una aplicación web fullstack diseñada para facilitar la administración de un cuerpo de árbitros y anotadores de baloncesto. Permite la gestión eficiente de partidos, semanas de competencia, asignaciones de árbitros, recursos educativos y comunicación con el público.

### Características Principales

- **Portal Público**: Información institucional, calendario de partidos, foro de noticias y reglamentos
- **Sistema de Autenticación**: Login con roles diferenciados (Administrador/Árbitro)
- **Gestión de Partidos**: Organización por semanas, asignación de árbitros, horarios y detalles
- **Confirmación de Disponibilidad**: Los árbitros pueden confirmar o rechazar asignaciones
- **Gestión de Usuarios**: Alta, baja y modificación de árbitros con perfiles personalizados
- **Recursos Educativos**: Biblioteca de documentos y materiales para capacitación
- **Panel Administrativo**: Control completo del sistema (usuarios, partidos, contenido)
- **Sistema de Foro**: Publicaciones con imágenes para comunicados importantes

---

## 🛠️ Tecnologías Utilizadas

### Backend
- **FastAPI** 0.128.0 - Framework web moderno y rápido
- **PostgreSQL** - Base de datos relacional
- **SQLAlchemy** 2.0.45 - ORM para Python
- **Python** 3.14
- **Uvicorn** - Servidor ASGI
- **Pydantic** - Validación de datos
- **Passlib** - Hash de contraseñas

### Frontend
- **Vue 3** 3.5.24 - Framework JavaScript progresivo
- **Vite** 7.2.4 - Build tool y dev server
- **Vue Router** 5.x - Navegación SPA
- **PrimeVue** 4.5.4 - Librería de componentes UI
- **Axios** 1.13.2 - Cliente HTTP
- **Tailwind CSS** - Framework de utilidades CSS

### DevOps
- **Docker** - Containerización
- **Docker Compose** - Orquestación de contenedores

---

## 📁 Estructura del Proyecto

```
caabmo-app/
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   │   ├── auth.py          # Autenticación y login
│   │   │   ├── users.py         # Gestión de usuarios
│   │   │   ├── weeks.py         # Gestión de semanas
│   │   │   ├── matches.py       # Gestión de partidos
│   │   │   ├── resources.py     # Documentos educativos
│   │   │   └── about.py         # Contenido del foro
│   │   ├── database.py          # Configuración de BD
│   │   ├── models.py            # Modelos SQLAlchemy
│   │   ├── schemas.py           # Esquemas Pydantic
│   │   └── main.py              # Aplicación FastAPI
│   ├── uploads/                 # Archivos subidos
│   │   ├── profiles/            # Fotos de perfil
│   │   ├── resources/           # Documentos
│   │   └── about/               # Imágenes del foro
│   ├── requirements.txt         # Dependencias Python
│   ├── init_db.py              # Script inicial de BD
│   └── migrate_*.py            # Scripts de migración
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── PublicHeader.vue # Header público
│   │   │   └── Sidebar.vue      # Sidebar admin
│   │   ├── views/
│   │   │   ├── Login.vue        # Página de login
│   │   │   ├── Dashboard.vue    # Dashboard admin
│   │   │   ├── RolArbitros.vue  # Gestión de partidos
│   │   │   ├── Usuarios.vue     # Gestión de usuarios
│   │   │   ├── Documentos.vue   # Gestión de recursos
│   │   │   ├── QuienesSomosAdmin.vue # Admin del foro
│   │   │   ├── Profile.vue      # Perfil de árbitro
│   │   │   ├── PublicHome.vue   # Inicio público
│   │   │   ├── PublicCalendar.vue # Calendario público
│   │   │   ├── PublicNosotros.vue # Quiénes somos
│   │   │   └── PublicReglamentos.vue # Reglamentos
│   │   ├── router/index.js      # Configuración de rutas
│   │   ├── services/api.js      # Servicios HTTP
│   │   └── main.js              # Entrada de la app
│   ├── public/                  # Archivos estáticos
│   └── package.json             # Dependencias Node
├── docker-compose.yml           # Configuración Docker
├── .gitignore                   # Archivos ignorados por Git
└── README.md                    # Este archivo
```

---

## 🚀 Instalación y Configuración

### Prerrequisitos

- Python 3.14+
- Node.js 18+
- PostgreSQL 12+
- Git

### 1. Clonar el Repositorio

```bash
git clone https://github.com/DannG04/CAABMO.git
cd CAABMO
```

### 2. Configurar Backend

#### a) Crear entorno virtual y instalar dependencias

```bash
cd backend
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate

pip install -r requirements.txt
```

#### b) Configurar Base de Datos PostgreSQL

1. Crear base de datos:
```sql
CREATE DATABASE caabmo_db;
```

2. Configurar variable de entorno (Windows PowerShell):
```powershell
$env:DATABASE_URL="postgresql://postgres:root@localhost:5432/caabmo_db"
```

Linux/Mac:
```bash
export DATABASE_URL="postgresql://postgres:root@localhost:5432/caabmo_db"
```

#### c) Inicializar base de datos

```bash
python init_db.py
python migrate_about.py
```

#### d) Iniciar servidor backend

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

El backend estará disponible en: `http://localhost:8000`
Documentación API: `http://localhost:8000/docs`

### 3. Configurar Frontend

```bash
cd frontend
npm install
npm run dev
```

El frontend estará disponible en: `http://localhost:5173`

---

## 🔐 Credenciales de Prueba

### Usuario Administrador
- **Usuario**: `admin`
- **Contraseña**: `admin123`
- **Rol**: Administrador (acceso completo)

### Usuario Árbitro (Ejemplo)
- **Usuario**: `arbitro1`
- **Contraseña**: `arbitro123`
- **Rol**: Árbitro (acceso limitado)

---

## 📋 Funcionalidades Detalladas

### Portal Público

#### Inicio
- Presentación de CAABMO
- Próximos partidos organizados por semana
- Foro con publicaciones destacadas
- Información de contacto

#### Calendario
- Visualización de partidos por semana
- Filtrado por semana
- Detalles completos de cada partido:
  - Título del juego
  - Horarios de entrada y salida
  - Color de playera
  - Árbitros asignados con estado de confirmación

#### Quiénes Somos
- Misión y visión de CAABMO
- Historia y valores institucionales

#### Reglamentos
- Documentos oficiales de baloncesto
- Manuales de procedimientos
- Guías para árbitros

### Panel de Administración

#### Dashboard
- Resumen de actividades
- Estadísticas rápidas
- Acceso rápido a funciones principales

#### Rol de Árbitros
- Gestión de semanas de competencia
- Creación y edición de partidos
- Asignación de árbitros a partidos
- Visualización del estado de confirmación
- Indicador visual de semana actual

#### Gestión de Usuarios
- Alta de nuevos árbitros y administradores
- Edición de perfiles
- Cambio de contraseñas
- Filtrado por rol

#### Documentos
- Subida de archivos PDF
- Categorización de recursos
- Eliminación de documentos obsoletos
- Descarga de materiales

#### Gestionar Contenido
- Edición de Misión y Visión (almacenamiento local)
- Gestión del Foro:
  - Crear publicaciones con texto e imagen
  - Editar contenido existente
  - Eliminar publicaciones
  - Ordenamiento por fecha

### Panel de Árbitro

#### Mi Perfil
- Visualización de datos personales
- Subida de foto de perfil
- Actualización de información de contacto
- Cambio de contraseña

#### Mis Partidos
- Visualización de asignaciones
- Confirmación de disponibilidad (Pendiente/Confirmado/Rechazado)
- Estados con colores distintivos:
  - Amarillo: Pendiente
  - Verde: Confirmado
  - Rojo: Rechazado

#### Documentos
- Acceso a materiales de capacitación
- Descarga de reglamentos
- Recursos educativos

---

## 🗄️ Modelo de Base de Datos

### Tablas Principales

#### `users`
- Información de usuarios (administradores y árbitros)
- Autenticación y roles
- Datos de perfil y contacto

#### `weeks`
- Semanas de competencia
- Descripción y estado (actual/pasada)

#### `matches`
- Partidos programados
- Horarios, día, título del juego
- Color de playera
- Relación con semana

#### `match_assignments`
- Asignación de árbitros a partidos
- Estado de confirmación (pending/confirmed/rejected)

#### `resources`
- Documentos y materiales educativos
- Archivos PDF
- Metadata

#### `about_sections`
- Publicaciones del foro
- Títulos, contenido, imágenes
- Ordenamiento y visibilidad

---

## 🎨 Paleta de Colores

- **Primario**: `#1e293b` / `#334155` (Azul oscuro)
- **Acento**: `#ef4444` / `#dc2626` (Rojo)
- **Estados**:
  - Pendiente: `#fef3c7` (Amarillo)
  - Confirmado: `#d1fae5` (Verde)
  - Rechazado: `#fee2e2` (Rojo claro)

---

## 📱 Responsive Design

La aplicación está completamente optimizada para:
- 🖥️ Desktop (1920px+)
- 💻 Laptop (1024px - 1920px)
- 📱 Tablet (768px - 1024px)
- 📱 Mobile (320px - 768px)

---

## 🔒 Seguridad

- Hash de contraseñas con Passlib (bcrypt)
- Autenticación basada en sesión
- Validación de roles en cada endpoint
- Sanitización de inputs
- CORS configurado para seguridad

---

## 🚢 Despliegue con Docker

### Construcción de imágenes

```bash
docker-compose build
```

### Iniciar servicios

```bash
docker-compose up -d
```

### Detener servicios

```bash
docker-compose down
```

---

## 📝 Scripts Útiles

### Backend

```bash
# Crear nuevo usuario admin
python init_db.py

# Agregar recursos de prueba
python add_test_resources.py

# Migración de base de datos
python migrate.py
```

### Frontend

```bash
# Desarrollo
npm run dev

# Build para producción
npm run build

# Preview de build
npm run preview
```

---

## 🐛 Troubleshooting

### El backend no inicia
- Verificar que PostgreSQL esté corriendo
- Revisar la variable `DATABASE_URL`
- Comprobar que las migraciones se ejecutaron

### El frontend no carga datos
- Verificar que el backend esté en puerto 8000
- Revisar la consola del navegador
- Comprobar CORS en `main.py`

### Error de autenticación
- Verificar credenciales
- Revisar que el usuario exista en la BD
- Comprobar que la contraseña esté hasheada

---

## 🤝 Contribución

Este proyecto es parte del sistema de gestión de CAABMO. Para contribuir:

1. Fork del repositorio
2. Crear rama feature (`git checkout -b feature/AmazingFeature`)
3. Commit cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir Pull Request

---

## 📄 Licencia

Este proyecto es propiedad de CAABMO - Cuerpo de Árbitros y Anotadores de Baloncesto de Miahuatlán, Oaxaca.

---

## 👥 Autor

**Dann García (DannG04)**
- GitHub: [@DannG04](https://github.com/DannG04)
- Email: 2022060488_li@unsis.edu.mx

---

## 🙏 Agradecimientos

- CAABMO por la oportunidad de desarrollar esta solución
- Comunidad de Vue.js y FastAPI por la documentación
- UNSIS por el apoyo educativo

---

**Desarrollado con ❤️ para CAABMO - Miahuatlán, Oaxaca 🏀**
