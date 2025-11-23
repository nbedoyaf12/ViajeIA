# ViajeIA - Tu Asistente Personal de Viajes

Aplicación web moderna para un asistente de viajes con arquitectura separada de frontend y backend.

## Estructura del Proyecto

```
ViajeIA/
├── frontend/          # Aplicación React
│   ├── src/
│   ├── package.json
│   └── vite.config.js
├── backend/           # API Python con FastAPI
│   ├── main.py
│   └── requirements.txt
└── README.md
```

## Tecnologías Utilizadas

- **Frontend**: React + Vite
- **Backend**: Python + FastAPI
- **IA**: Google Gemini Pro API
- **Estilos**: CSS moderno con gradientes azules

## Instalación y Ejecución

### Backend

**Importante**: Necesitas usar un entorno virtual (virtual environment) para instalar las dependencias en macOS.

1. Crea y activa un entorno virtual (si aún no lo has hecho):
```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Navega a la carpeta del backend:
```bash
cd backend
```

3. Instala las dependencias:
```bash
pip install -r requirements.txt
```

4. Ejecuta el servidor:
```bash
python main.py
```

El backend estará disponible en `http://localhost:8000`

**Nota**: Cada vez que abras una nueva terminal, necesitas activar el entorno virtual con:
```bash
source .venv/bin/activate
```

### Frontend

**Opción 1: Usando el script (recomendado)**

```bash
cd frontend
./start.sh
```

**Opción 2: Manualmente**

1. Navega a la carpeta del frontend:
```bash
cd frontend
```

2. Instala las dependencias (solo la primera vez):
```bash
npm install
```

3. Ejecuta el servidor de desarrollo:
```bash
npm run dev
```

El frontend estará disponible en `http://localhost:3000`

**⚠️ Importante**: El frontend debe estar en `http://localhost:3000` (NO en `localhost:8000` que es el backend)

## Características

- ✅ Título: "ViajeIA - Tu Asistente Personal de Viajes"
- ✅ Campo de texto para preguntas
- ✅ Botón "Planificar mi viaje"
- ✅ Área de respuestas
- ✅ Diseño moderno con colores azules y blancos
- ✅ Comunicación entre frontend y backend
- ✅ **Integración con Google Gemini Pro** para respuestas inteligentes sobre viajes

## Integración con Gemini

La aplicación utiliza Google Gemini Pro para generar respuestas inteligentes sobre viajes. Cuando un usuario hace una pregunta, se envía a Gemini que actúa como un asistente experto de viajes.

La API key de Gemini está configurada en el archivo `backend/main.py`. **Nota de seguridad**: Para producción, considera usar variables de entorno en lugar de hardcodear la API key.

## Próximos Pasos

- Historial de conversaciones
- Sugerencias de destinos personalizadas
- Planificación detallada de itinerarios
- Integración con APIs de viajes para información en tiempo real

