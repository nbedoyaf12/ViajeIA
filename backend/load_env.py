"""
Utilidad para cargar variables de entorno desde archivo .env
Úsalo en desarrollo para cargar automáticamente las variables desde .env
"""
import os
from pathlib import Path

def load_env_file():
    """
    Carga variables de entorno desde un archivo .env en la carpeta backend
    """
    env_path = Path(__file__).parent / '.env'
    
    if env_path.exists():
        print(f"📄 Cargando variables de entorno desde: {env_path}")
        with open(env_path, 'r') as f:
            for line in f:
                line = line.strip()
                # Ignorar comentarios y líneas vacías
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    key = key.strip()
                    value = value.strip()
                    # No sobrescribir variables que ya existen
                    if key and value and key not in os.environ:
                        os.environ[key] = value
                        # No mostrar valores completos por seguridad
                        print(f"   ✅ {key} configurada")
        print("✅ Variables de entorno cargadas")
    else:
        print(f"⚠️ Archivo .env no encontrado en {env_path}")
        print("   Crea un archivo .env basado en .env.example")

