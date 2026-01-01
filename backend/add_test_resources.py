import os
import sys
from sqlalchemy.orm import Session
from app.database import engine, SessionLocal
from app.models import Resource

def add_test_resources():
    """Agregar recursos de prueba a la base de datos"""
    db = SessionLocal()
    
    try:
        # Crear algunos documentos de prueba
        test_documents = [
            Resource(
                title="Hoja de anotación Oficial",
                file_url="uploads/test_anotacion.pdf",
                type="documento"
            ),
            Resource(
                title="Ejemplo de reporte a jugador",
                file_url="uploads/test_reporte.pdf",
                type="documento"
            ),
            Resource(
                title="Reglamento FIBA 2025 Oficial",
                file_url="uploads/test_reglamento_fiba.pdf",
                type="reglamento"
            ),
            Resource(
                title="Mecánica de Arbitraje para 2 Personas",
                file_url="uploads/test_mecanica.pdf",
                type="reglamento"
            )
        ]
        
        # Verificar si ya existen recursos
        existing_count = db.query(Resource).count()
        if existing_count > 0:
            print(f"Ya existen {existing_count} recursos en la base de datos.")
            response = input("¿Desea agregar recursos de prueba adicionales? (s/n): ")
            if response.lower() != 's':
                print("Operación cancelada.")
                return
        
        # Agregar recursos
        for resource in test_documents:
            db.add(resource)
        
        db.commit()
        print(f"✓ Se agregaron {len(test_documents)} recursos de prueba exitosamente")
        print("\nRecursos agregados:")
        for resource in test_documents:
            print(f"  - {resource.title} ({resource.type})")
        
    except Exception as e:
        print(f"Error: {str(e)}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("Agregando recursos de prueba...")
    add_test_resources()
