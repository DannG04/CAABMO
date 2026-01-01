"""
Script para inicializar la base de datos con datos de prueba
"""
from app.database import SessionLocal, engine
from app.models import Base, User, Week, Match, Resource
import bcrypt

def get_password_hash(password: str) -> str:
    """Hash a password using bcrypt"""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def init_db():
    # Crear todas las tablas
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Verificar si ya hay datos
        existing_user = db.query(User).first()
        if existing_user:
            print("✅ La base de datos ya tiene datos. No se insertarán datos de prueba.")
            return
        
        print("📊 Inicializando base de datos con datos de prueba...")
        
        # Crear usuarios de prueba
        admin = User(
            full_name="Alejandro Jarillo",
            username="admin",
            password_hash=get_password_hash("admin123"),
            role="admin",
            is_active=True
        )
        
        arbitro1 = User(
            full_name="Juan López Ruiz",
            username="juan.lopez",
            password_hash=get_password_hash("arbitro123"),
            role="arbitro",
            is_active=True
        )
        
        arbitro2 = User(
            full_name="Luis Canseco Juárez",
            username="luis.canseco",
            password_hash=get_password_hash("arbitro123"),
            role="arbitro",
            is_active=False
        )
        
        arbitro3 = User(
            full_name="René Pacheco Martínez",
            username="rene.pacheco",
            password_hash=get_password_hash("arbitro123"),
            role="arbitro",
            is_active=True
        )
        
        db.add_all([admin, arbitro1, arbitro2, arbitro3])
        db.commit()
        print("✅ Usuarios creados")
        
        # Crear semanas
        week1 = Week(
            description="Semana del 29 de Sep al 05 de Oct",
            is_current=True
        )
        
        week2 = Week(
            description="Semana del 06 de Oct al 12 de Oct",
            is_current=False
        )
        
        db.add_all([week1, week2])
        db.commit()
        print("✅ Semanas creadas")
        
        # Crear partidos de ejemplo
        match1 = Match(
            week_id=week1.id,
            day="Viernes",
            game_title="Final libre varonil",
            entry_time="18:00",
            exit_time="20:00",
            shirt_color="Gris"
        )
        match1.assigned_referees = [arbitro1, arbitro3]
        
        match2 = Match(
            week_id=week1.id,
            day="Sábado",
            game_title="Semifinal juvenil",
            entry_time="16:00",
            exit_time="18:00",
            shirt_color="Negro"
        )
        match2.assigned_referees = [arbitro1]
        
        match3 = Match(
            week_id=week1.id,
            day="Domingo",
            game_title="Final juvenil varonil",
            entry_time="12:00",
            exit_time="14:00",
            shirt_color="Gris"
        )
        match3.assigned_referees = [arbitro3]
        
        db.add_all([match1, match2, match3])
        db.commit()
        print("✅ Partidos creados")
        
        # Crear recursos de ejemplo
        resource1 = Resource(
            title="Reglamento FIBA 2025 Oficial",
            file_url="uploads/reglamento_fiba_2025.pdf",
            type="reglamento"
        )
        
        resource2 = Resource(
            title="Mecánica de Arbitraje para 2 Personas",
            file_url="uploads/mecanica_arbitraje.pdf",
            type="reglamento"
        )
        
        resource3 = Resource(
            title="Hoja de anotación Oficial",
            file_url="uploads/hoja_anotacion.pdf",
            type="documento"
        )
        
        resource4 = Resource(
            title="Ejemplo de reporte a jugador",
            file_url="uploads/reporte_jugador.pdf",
            type="documento"
        )
        
        db.add_all([resource1, resource2, resource3, resource4])
        db.commit()
        print("✅ Recursos creados")
        
        print("\n✨ Base de datos inicializada correctamente!")
        print("\n📝 Credenciales de prueba:")
        print("   Admin:")
        print("     - Usuario: admin")
        print("     - Contraseña: admin123")
        print("\n   Árbitro:")
        print("     - Usuario: juan.lopez")
        print("     - Contraseña: arbitro123")
        
    except Exception as e:
        print(f"❌ Error al inicializar la base de datos: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    init_db()
