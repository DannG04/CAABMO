from sqlalchemy import create_engine, text
import os

# Obtener la URL de la base de datos desde las variables de entorno
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:root@localhost:5432/caabmo_db")

# Crear engine
engine = create_engine(DATABASE_URL)

def migrate():
    """
    Crea la tabla about_sections en la base de datos.
    """
    with engine.connect() as conn:
        print("Conectado a la base de datos exitosamente!")
        print("Ejecutando migración...")
        
        # Crear tabla about_sections
        print("Creando tabla about_sections...")
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS about_sections (
                id SERIAL PRIMARY KEY,
                title VARCHAR NOT NULL,
                content VARCHAR NOT NULL,
                image_url VARCHAR,
                "order" INTEGER DEFAULT 0,
                is_active BOOLEAN DEFAULT TRUE
            );
        """))
        conn.commit()
        
        print("\n✅ Migración completada exitosamente!")
        print("   - Tabla about_sections creada")

if __name__ == "__main__":
    try:
        migrate()
    except Exception as e:
        print(f"\n❌ Error en la migración: {e}")
