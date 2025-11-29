# 🏗️ Arquitectura del Proyecto - ViajeIA

Documentación completa de la arquitectura, estructura y flujo de datos del proyecto ViajeIA.

---

## 📋 Tabla de Contenidos

1. [Estructura del Proyecto](#estructura-del-proyecto)
2. [Tecnologías Utilizadas](#tecnologías-utilizadas)
3. [Flujo de Datos](#flujo-de-datos)
4. [Arquitectura de Componentes](#arquitectura-de-componentes)
5. [Comunicación entre Componentes](#comunicación-entre-componentes)

---

## Estructura del Proyecto

### Árbol de Directorios Completo

```
ViajeIA/
│
├── backend/                          # Servidor backend (FastAPI)
│   ├── main.py                       # Aplicación principal FastAPI
│   ├── load_env.py                   # Utilidad para cargar variables de entorno
│   ├── requirements.txt              # Dependencias de Python
│   ├── start.sh                      # Script para iniciar el backend
│   ├── README.md                     # Documentación del backend
│   ├── README_SECURITY.md            # Guía de seguridad del backend
│   ├── OPENWEATHER_SETUP.md          # Guía de configuración OpenWeatherMap
│   ├── UNSPLASH_SETUP.md             # Guía de configuración Unsplash
│   ├── railway.json                  # Configuración Railway (si aplica)
│   ├── render.yaml                   # Configuración Render (si aplica)
│   ├── logs/                         # Directorio de logs
│   │   └── main.log                  # Archivo de logs principal
│   └── .env                          # Variables de entorno (no se sube a Git)
│
├── frontend/                         # Aplicación frontend (React + Vite)
│   ├── src/
│   │   ├── App.jsx                   # Componente principal de React
│   │   ├── App.css                   # Estilos del componente principal
│   │   ├── main.jsx                  # Punto de entrada de React
│   │   └── index.css                 # Estilos globales
│   ├── index.html                    # HTML principal
│   ├── package.json                  # Dependencias de Node.js
│   ├── vite.config.js                # Configuración de Vite
│   ├── start.sh                      # Script para iniciar el frontend
│   └── node_modules/                 # Dependencias instaladas (no se sube a Git)
│
├── docs/                             # Documentación del proyecto
│   ├── API_DOCUMENTATION.md          # Documentación completa de la API
│   └── ARQUITECTURA.md               # Este archivo
│
├── .gitignore                        # Archivos ignorados por Git
├── README.md                         # Documentación principal del proyecto
├── SECURITY.md                       # Guía de seguridad
├── SETUP_LOCAL.md                    # Guía de configuración local
├── CHANGELOG_SECURITY.md             # Registro de cambios de seguridad
├── start_all.sh                      # Script para iniciar frontend y backend
├── start_backend.sh                  # Script para iniciar solo el backend
└── stop_servers.sh                   # Script para detener los servidores
```

---

## Tecnologías Utilizadas

### Backend

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| **Python** | 3.9+ | Lenguaje de programación del backend |
| **FastAPI** | 0.115.0+ | Framework web moderno y rápido para construir APIs |
| **Uvicorn** | 0.30.0+ | Servidor ASGI de alto rendimiento |
| **Pydantic** | 2.9.0+ | Validación de datos y modelos |
| **Google Generative AI** | 0.8.0+ | SDK para interactuar con Gemini AI |
| **Requests** | 2.31.0+ | Cliente HTTP para llamadas a APIs externas |
| **ReportLab** | 4.0.0+ | Generación de PDFs |
| **Pillow** | 10.0.0+ | Procesamiento de imágenes para PDFs |
| **pytz** | 2024.1+ | Manejo de zonas horarias |

### Frontend

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| **React** | 18.x | Biblioteca de JavaScript para construir interfaces de usuario |
| **Vite** | 5.x | Herramienta de construcción y desarrollo rápida |
| **Axios** | 1.x | Cliente HTTP para comunicarse con el backend |
| **JavaScript (ES6+)** | - | Lenguaje de programación del frontend |

### Inteligencia Artificial

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| **Google Gemini 2.5 Flash** | - | Modelo de IA para generar respuestas sobre viajes |

### APIs Externas

| API | Propósito |
|-----|-----------|
| **OpenWeatherMap API** | Obtener información del clima actual de ciudades |
| **Unsplash API** | Obtener fotos de alta calidad de destinos |
| **REST Countries API** | Obtener información de países (moneda, timezone) |
| **ExchangeRate API** | Obtener tipos de cambio de monedas |
| **WorldTimeAPI** | Obtener información de zonas horarias (fallback) |

### Comunicación

| Protocolo/Formato | Propósito |
|-------------------|-----------|
| **HTTP/HTTPS** | Protocolo de comunicación entre frontend y backend |
| **JSON** | Formato de intercambio de datos |
| **CORS** | Permite comunicación entre dominios diferentes |

---

## Flujo de Datos

### Diagrama de Flujo Completo

```
┌─────────────────┐
│   Usuario       │
│  (Navegador)    │
└────────┬────────┘
         │
         │ 1. Usuario escribe pregunta
         │    y hace clic en "Planificar"
         ▼
┌─────────────────────────────────────┐
│         FRONTEND (React)            │
│  ┌───────────────────────────────┐  │
│  │  App.jsx                      │  │
│  │  - Captura entrada del usuario│  │
│  │  - Valida formato básico      │  │
│  │  - Prepara datos del formulario│ │
│  └───────────────────────────────┘  │
└────────┬─────────────────────────────┘
         │
         │ 2. HTTP POST Request
         │    Content-Type: application/json
         │    Body: { pregunta, historial }
         ▼
┌─────────────────────────────────────┐
│      BACKEND (FastAPI)              │
│  ┌───────────────────────────────┐  │
│  │  Validación de Entrada        │  │
│  │  - Verificar pregunta no vacía│  │
│  │  - Verificar longitud (10-500)│  │
│  │  - Limpiar y normalizar       │  │
│  │  - Obtener IP del cliente     │  │
│  └───────────────────────────────┘  │
│         │                            │
│         │ 3. Extraer destino          │
│         ▼                            │
│  ┌───────────────────────────────┐  │
│  │  APIs Externas (Paralelo)     │  │
│  │  - OpenWeatherMap (clima)     │  │
│  │  - Unsplash (fotos)           │  │
│  │  - REST Countries (moneda)    │  │
│  │  - WorldTimeAPI (hora)        │  │
│  └───────────────────────────────┘  │
│         │                            │
│         │ 4. Construir prompt        │
│         │    optimizado              │
│         ▼                            │
│  ┌───────────────────────────────┐  │
│  │  Google Gemini 2.5 Flash      │  │
│  │  - Generar respuesta          │  │
│  │  - Validar políticas          │  │
│  └───────────────────────────────┘  │
│         │                            │
│         │ 5. Procesar respuesta      │
│         │    - Post-procesamiento    │
│         │    - Formatear emojis      │
│         │    - Asegurar negritas     │
│         ▼                            │
│  ┌───────────────────────────────┐  │
│  │  Construir RespuestaViaje      │  │
│  │  - respuesta (texto)          │  │
│  │  - fotos (array)              │  │
│  │  - info_destino (object)      │  │
│  └───────────────────────────────┘  │
└────────┬─────────────────────────────┘
         │
         │ 6. HTTP Response (200 OK)
         │    Content-Type: application/json
         │    Body: { respuesta, fotos, info_destino }
         ▼
┌─────────────────────────────────────┐
│         FRONTEND (React)            │
│  ┌───────────────────────────────┐  │
│  │  Procesamiento de Respuesta   │  │
│  │  - Renderizar texto Markdown  │  │
│  │  - Mostrar fotos en grid      │  │
│  │  - Mostrar panel lateral      │  │
│  │  - Actualizar historial       │  │
│  └───────────────────────────────┘  │
└────────┬─────────────────────────────┘
         │
         │ 7. Visualización
         ▼
┌─────────────────┐
│   Usuario       │
│  (Navegador)    │
│  Ve resultado   │
└─────────────────┘
```

### Flujo Detallado Paso a Paso

#### 1. Entrada del Usuario (Frontend)

**Ubicación:** `frontend/src/App.jsx`

- El usuario completa el formulario inicial (destino, fecha, presupuesto, preferencia)
- O escribe una pregunta libre en el campo de texto
- Al hacer clic en "Planificar mi viaje", se ejecuta `handleSubmit()`

**Datos enviados:**
```javascript
{
  pregunta: "Quiero viajar a París en diciembre",
  historial: [
    { pregunta: "...", respuesta: "..." }
  ]
}
```

#### 2. Validación del Backend

**Ubicación:** `backend/main.py` - función `planificar_viaje()`

**Validaciones realizadas:**
1. ✅ Verificar que `pregunta` no esté vacía o sea `None`
2. ✅ Verificar que no sea solo espacios en blanco
3. ✅ Limpiar y normalizar la pregunta
4. ✅ Validar longitud mínima (10 caracteres)
5. ✅ Validar longitud máxima (500 caracteres)
6. ✅ Registrar IP del cliente para monitoreo

**Si falla:** Retorna error 400 con mensaje descriptivo

#### 3. Extracción de Contexto

**Ubicación:** `backend/main.py` - función `extraer_destino()`

- Extrae el nombre del destino de la pregunta usando expresiones regulares
- Si no encuentra destino en la pregunta actual, busca en el historial
- Usa el destino para obtener información adicional

#### 4. Llamadas a APIs Externas (Paralelo)

**Ubicación:** `backend/main.py` - funciones auxiliares

**APIs llamadas:**
- `obtener_clima_ciudad()` → OpenWeatherMap API
- `obtener_fotos_destino()` → Unsplash API
- `obtener_info_moneda()` → REST Countries + ExchangeRate API
- `obtener_diferencia_horaria()` → pytz + WorldTimeAPI

**Manejo de errores:**
- 401: Error de autenticación → Log crítico + HTTPException 401
- 429: Límite de tasa → Log warning + HTTPException 429
- Otros: Se registran pero no bloquean el flujo principal

#### 5. Construcción del Prompt Optimizado

**Ubicación:** `backend/main.py` - función `planificar_viaje()`

**Componentes del prompt:**
- `SYSTEM_PROMPT`: "Asistente experto en viajes. Respuestas prácticas y concisas."
- Contexto del historial (últimos 3 mensajes)
- Información del clima (si está disponible)
- Pregunta limpia del usuario

**Formato:**
```
{SYSTEM_PROMPT}

Eres Alex, consultor de viajes...
[Contexto previo]
[Clima]
Pregunta: {pregunta_limpia}
```

#### 6. Llamada a Google Gemini 2.5 Flash

**Ubicación:** `backend/main.py` - `model.generate_content(prompt)`

**Procesamiento:**
- Envía el prompt optimizado a Gemini
- Recibe la respuesta generada
- Valida políticas de seguridad:
  - Verifica `prompt_feedback.block_reason`
  - Verifica `candidates[].finish_reason` (SAFETY, RECITATION)
  - Detecta errores de autenticación (401, 403)
  - Detecta límites de tasa (429)

**Si falla:** Retorna error apropiado (400, 401, 429)

#### 7. Post-procesamiento de la Respuesta

**Ubicación:** `backend/main.py` - función `planificar_viaje()`

**Transformaciones:**
- Reemplazar símbolos antiguos (», Þ, u, D, X) por emojis correctos
- Asegurar que títulos estén en negrita: `**🏨 ALOJAMIENTO:**`
- Limpiar formato para consistencia

#### 8. Construcción de la Respuesta Final

**Ubicación:** `backend/main.py` - `RespuestaViaje`

**Estructura:**
```python
RespuestaViaje(
    respuesta=respuesta_texto,  # Texto formateado de Gemini
    status="success",
    fotos=fotos_urls,  # Array de URLs de Unsplash
    info_destino={  # Objeto con clima, moneda, hora
        "clima": {...},
        "moneda": {...},
        "hora": {...}
    }
)
```

#### 9. Visualización en el Frontend

**Ubicación:** `frontend/src/App.jsx`

**Renderizado:**
- **Respuesta:** Se muestra en un contenedor con `white-space: pre-wrap` para preservar formato Markdown
- **Fotos:** Grid de 3 columnas con imágenes de Unsplash
- **Panel lateral:** Información de clima, moneda y hora local
- **Historial:** Lista de preguntas y respuestas anteriores
- **Actualización de estado:** Se guarda en `historial` y `destinosGuardados`

---

## Arquitectura de Componentes

### Backend (FastAPI)

```
main.py
├── Configuración
│   ├── Carga de variables de entorno (.env)
│   ├── Configuración de logging (archivo + consola)
│   └── Configuración de CORS
│
├── Modelos Pydantic
│   ├── MensajeHistorial
│   ├── PreguntaViaje
│   ├── RespuestaViaje
│   └── SolicitudPDF
│
├── Endpoints
│   ├── GET / (raíz)
│   ├── GET /api/health (monitoreo)
│   ├── POST /api/planificar (planificación de viajes)
│   └── POST /api/descargar-pdf (generación de PDF)
│
├── Funciones de Utilidad
│   ├── limpiar_pregunta() (validación y limpieza)
│   ├── extraer_destino() (extracción de destino)
│   ├── obtener_clima_ciudad() (OpenWeatherMap)
│   ├── obtener_fotos_destino() (Unsplash)
│   ├── obtener_info_moneda() (REST Countries + ExchangeRate)
│   ├── obtener_diferencia_horaria() (pytz + WorldTimeAPI)
│   └── generar_pdf_itinerario() (ReportLab)
│
└── Manejo de Errores
    ├── Validación de entrada (400)
    ├── Autenticación (401)
    ├── Límite de tasa (429)
    └── Seguridad de contenido (400)
```

### Frontend (React)

```
App.jsx
├── Estado del Formulario
│   ├── datosViaje (destino, fecha, presupuesto, preferencia)
│   └── formularioCompleto (flag)
│
├── Estado de Preguntas
│   ├── pregunta (texto actual)
│   ├── respuesta (respuesta de Alex)
│   └── cargando (estado de carga)
│
├── Estado de Datos Adicionales
│   ├── fotos (fotos del destino)
│   ├── infoDestino (clima, moneda, hora)
│   └── historial (conversaciones anteriores)
│
├── Estado de Persistencia
│   ├── destinosGuardados (localStorage)
│   └── mostrarViajesGuardados (flag)
│
└── Funciones Principales
    ├── handleFormularioSubmit() (envío del formulario)
    ├── handleSubmit() (envío de pregunta)
    ├── toggleFavorito() (marcar/desmarcar favorito)
    ├── cargarDestinoGuardado() (cargar viaje guardado)
    ├── handleDescargarPDF() (descargar PDF)
    └── handleNuevoViaje() (reiniciar formulario)
```

---

## Comunicación entre Componentes

### Protocolo HTTP/JSON

#### Request (Frontend → Backend)

```http
POST /api/planificar HTTP/1.1
Host: localhost:8000
Content-Type: application/json

{
  "pregunta": "Quiero viajar a París",
  "historial": [...]
}
```

#### Response (Backend → Frontend)

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "respuesta": "...",
  "status": "success",
  "fotos": [...],
  "info_destino": {...}
}
```

### CORS (Cross-Origin Resource Sharing)

**Configuración:** `backend/main.py`

```python
allowed_origins = [
    "http://localhost:3000",  # Vite dev server
    "http://localhost:5173",  # Vite alternativa
]
```

Permite que el frontend en `localhost:3000` se comunique con el backend en `localhost:8000`.

### Manejo de Errores HTTP

| Código | Significado | Acción del Frontend |
|--------|-------------|---------------------|
| 200 | OK | Procesar respuesta y mostrar al usuario |
| 400 | Bad Request | Mostrar mensaje de error de validación |
| 401 | Unauthorized | Mostrar mensaje de error de autenticación |
| 429 | Too Many Requests | Mostrar mensaje de límite excedido |
| 500 | Internal Server Error | Mostrar mensaje de error genérico |

---

## Flujo de Seguridad y Validación

### Capas de Validación

1. **Frontend (Básica)**
   - Validación de campos requeridos
   - Validación de formato de fecha
   - Prevención de envíos múltiples

2. **Backend (Robusta)**
   - Validación de longitud (10-500 caracteres)
   - Validación de contenido (no vacío, no solo espacios)
   - Limpieza y normalización
   - Detección de contenido bloqueado

3. **Gemini AI (Políticas)**
   - Validación de políticas de contenido
   - Detección de contenido inapropiado
   - Bloqueo automático si es necesario

### Logging y Monitoreo

**Niveles de Log:**
- **INFO:** Solicitudes válidas, operaciones exitosas
- **WARNING:** Validaciones fallidas, límites de tasa, contenido bloqueado
- **CRITICAL:** Errores de autenticación

**Información registrada:**
- IP del cliente
- Longitud de la pregunta
- Tipo de error
- Timestamp

---

## Persistencia de Datos

### Frontend (LocalStorage)

**Datos guardados:**
- `destinosGuardados`: Array de viajes guardados/favoritos
- Incluye: destino, fecha, presupuesto, preferencia, historial, fotos, infoDestino

**Ventajas:**
- Persistencia entre sesiones
- No requiere base de datos
- Rápido y simple

**Limitaciones:**
- Solo disponible en el navegador del usuario
- Límite de tamaño (~5-10MB)

### Backend (Sin Persistencia)

El backend es **stateless** (sin estado):
- No guarda datos entre solicitudes
- Cada solicitud es independiente
- El historial se envía desde el frontend

---

## Optimizaciones Implementadas

### 1. Prompt Optimizado
- Reducción de ~70-80% en tokens
- Solo información esencial
- Historial limitado a últimos 3 mensajes

### 2. Llamadas Paralelas
- APIs externas se llaman en paralelo cuando es posible
- Reduce tiempo total de respuesta

### 3. Validación Temprana
- Validación antes de llamar a APIs externas
- Evita consumo innecesario de recursos

### 4. Caché de Variables de Entorno
- Variables cargadas una vez al inicio
- No se recargan en cada solicitud

---

## Escalabilidad

### Limitaciones Actuales

- **Backend:** Servidor único (no distribuido)
- **Frontend:** Aplicación cliente (no requiere servidor)
- **APIs Externas:** Límites de tasa de terceros

### Mejoras Futuras Posibles

- Implementar rate limiting en el backend
- Agregar caché para respuestas comunes
- Implementar base de datos para historial persistente
- Agregar autenticación de usuarios
- Implementar balanceador de carga para múltiples instancias

---

**Última actualización:** Noviembre 2024

