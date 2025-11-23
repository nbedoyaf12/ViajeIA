# ViajeIA - Backend

Backend del asistente de viajes usando FastAPI.

## Instalación

**Importante**: Asegúrate de estar en un entorno virtual antes de instalar.

1. Activa el entorno virtual (desde la raíz del proyecto):
```bash
source ../.venv/bin/activate
```

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

Si tienes problemas, asegúrate de tener las herramientas actualizadas:
```bash
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

## Ejecutar el servidor

Con el entorno virtual activado:

```bash
python main.py
```

O usando uvicorn directamente:

```bash
uvicorn main:app --reload --port 8000
```

El servidor estará disponible en `http://localhost:8000`

## Documentación de la API

Una vez que el servidor esté corriendo, puedes ver la documentación interactiva en:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

