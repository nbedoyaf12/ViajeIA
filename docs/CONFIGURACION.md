# ⚙️ Configuración del Proyecto - ViajeIA

Documentación completa de la configuración del proyecto, incluyendo variables de entorno, constantes del sistema y configuración del modelo de IA.

---

## 📋 Tabla de Contenidos

1. [Variables de Entorno](#variables-de-entorno)
2. [Constantes del Sistema](#constantes-del-sistema)
3. [Configuración del Modelo de IA](#configuración-del-modelo-de-ia)
4. [Configuración de Logging](#configuración-de-logging)
5. [Configuración de CORS](#configuración-de-cors)

---

## Variables de Entorno

### Archivo: `backend/.env`

El archivo `.env` contiene todas las variables de entorno necesarias para el funcionamiento del backend. Este archivo **NO** se sube a Git (está en `.gitignore`).

#### Estructura del Archivo

```env
# ============================================================================
# VARIABLES DE ENTORNO - VIAJEIA BACKEND
# ============================================================================

# API Key de Google Gemini (OBLIGATORIA)
GEMINI_API_KEY=tu_api_key_de_gemini_aqui

# API Key de OpenWeatherMap (OPCIONAL - para funcionalidad de clima)
OPENWEATHER_API_KEY=tu_api_key_de_openweathermap_aqui

# API Key de Unsplash (OPCIONAL - para fotos del destino)
UNSPLASH_ACCESS_KEY=tu_api_key_de_unsplash_aqui

# Puerto del servidor (desarrollo local)
PORT=8000
```

### Variables Detalladas

#### GEMINI_API_KEY (OBLIGATORIA)

**Tipo:** String  
**Requerida:** ✅ Sí  
**Descripción:** API key de Google Gemini para generar respuestas de IA.

**Cómo obtenerla:**
1. Ve a https://makersuite.google.com/app/apikey
2. Inicia sesión con tu cuenta de Google
3. Haz clic en "Create API Key"
4. Copia la key y pégala en `.env`

**Validación:**
- Si no está configurada, el servidor **no iniciará**
- Se valida al importar el módulo y al iniciar el servidor
- Se registra un error crítico si falta

**Ejemplo:**
```env
GEMINI_API_KEY=AIzaSyB2xKcrBaIAzDLoboVGVbVgF8QhVcw2YCo
```

#### OPENWEATHER_API_KEY (OPCIONAL)

**Tipo:** String  
**Requerida:** ❌ No  
**Descripción:** API key de OpenWeatherMap para obtener información del clima actual de ciudades.

**Cómo obtenerla:**
1. Ve a https://openweathermap.org/api
2. Crea una cuenta gratuita
3. Ve a la sección "API keys"
4. Copia tu key y pégala en `.env`

**Comportamiento:**
- Si no está configurada, la funcionalidad del clima no estará disponible
- Se registra una advertencia al iniciar el servidor
- No bloquea el funcionamiento del sistema

**Ejemplo:**
```env
OPENWEATHER_API_KEY=573d3adfe5c228f05e4f7d7d1e2df866
```

#### UNSPLASH_ACCESS_KEY (OPCIONAL)

**Tipo:** String  
**Requerida:** ❌ No  
**Descripción:** API key de Unsplash para obtener fotos de alta calidad de destinos.

**Cómo obtenerla:**
1. Ve a https://unsplash.com/developers
2. Crea una cuenta
3. Crea una nueva aplicación
4. Copia el "Access Key" y pégala en `.env`

**Comportamiento:**
- Si no está configurada, las fotos no estarán disponibles
- Se registra una advertencia al iniciar el servidor
- No bloquea el funcionamiento del sistema

**Ejemplo:**
```env
UNSPLASH_ACCESS_KEY=gBK6oKE8NxyOyypl6KiyolaJ2zE2uY6za0hIGYL7ErY
```

#### PORT (OPCIONAL)

**Tipo:** Integer  
**Requerida:** ❌ No  
**Descripción:** Puerto en el que el servidor FastAPI escuchará las peticiones.

**Valor por defecto:** `8000`  
**Comportamiento:**
- En desarrollo local, se usa el puerto 8000
- En producción (Railway/Render), se usa la variable `$PORT` del sistema
- El código usa `uvicorn.run(app, host="0.0.0.0", port=8000)`

**Ejemplo:**
```env
PORT=8000
```

### Carga de Variables de Entorno

**Ubicación:** `backend/main.py` (líneas 23-32)

El sistema carga automáticamente las variables desde `.env` al iniciar:

```python
if os.path.exists(os.path.join(os.path.dirname(__file__), '.env')):
    try:
        from load_env import load_env_file
        load_env_file()
    except ImportError:
        pass
```

**Comportamiento:**
- Solo se carga en desarrollo (si existe el archivo `.env`)
- En producción, las variables vienen del sistema
- No sobrescribe variables que ya existen en el entorno

---

## Constantes del Sistema

### Ubicación: `backend/main.py` (líneas 38-45)

Las constantes del sistema están definidas al inicio del archivo `main.py` después de la configuración de CORS.

#### SYSTEM_PROMPT

**Tipo:** String  
**Valor:** `"Asistente experto en viajes. Respuestas prácticas y concisas."`

**Descripción:** Prompt del sistema optimizado que se incluye al inicio de cada solicitud a Gemini AI.

**Uso:**
- Se combina con la pregunta del usuario para crear el prompt completo
- Proporciona contexto básico al modelo de IA
- Optimizado para reducir consumo de tokens

**Ejemplo en el código:**
```python
SYSTEM_PROMPT = "Asistente experto en viajes. Respuestas prácticas y concisas."
```

#### MAX_QUESTION_LENGTH

**Tipo:** Integer  
**Valor:** `500`

**Descripción:** Longitud máxima permitida para las preguntas del usuario (en caracteres).

**Propósito:**
- Evita procesar entradas innecesariamente largas
- Reduce el consumo de tokens en Gemini AI
- Previene abusos y mejora el rendimiento

**Validación:**
- Se valida después de limpiar y normalizar la pregunta
- Si excede 500 caracteres, se rechaza con error 400
- **No se aplica truncamiento automático**

**Ejemplo en el código:**
```python
MAX_QUESTION_LENGTH = 500  # Máxima longitud de pregunta para evitar consumo excesivo de tokens
```

#### MIN_QUESTION_LENGTH

**Tipo:** Integer  
**Valor:** `10`

**Descripción:** Longitud mínima requerida para las preguntas del usuario (en caracteres).

**Propósito:**
- Evita procesar entradas vacías o muy cortas
- Asegura que la pregunta tenga contenido suficiente
- Reduce llamadas innecesarias a la API

**Validación:**
- Se valida después de limpiar y normalizar la pregunta
- Si tiene menos de 10 caracteres, se rechaza con error 400
- Se aplica después de eliminar espacios extra

**Ejemplo en el código:**
```python
MIN_QUESTION_LENGTH = 10   # Mínima longitud de pregunta para evitar entradas vacías o muy cortas
```

### Función de Limpieza

**Ubicación:** `backend/main.py` (líneas 47-60)

**Función:** `limpiar_pregunta(pregunta: str) -> str`

**Descripción:** Limpia y normaliza la pregunta del usuario antes de validar y procesar.

**Transformaciones aplicadas:**
1. Elimina espacios al inicio y final (`strip()`)
2. Normaliza espacios múltiples a un solo espacio
3. Elimina caracteres de control innecesarios

**Ejemplo:**
```python
def limpiar_pregunta(pregunta: str) -> str:
    pregunta_limpia = pregunta.strip()
    pregunta_limpia = re.sub(r'\s+', ' ', pregunta_limpia)
    pregunta_limpia = re.sub(r'[\x00-\x08\x0B-\x0C\x0E-\x1F\x7F]', '', pregunta_limpia)
    return pregunta_limpia
```

---

## Configuración del Modelo de IA

### Modelo: Gemini 2.5 Flash

**Ubicación:** `backend/main.py` (líneas 154-171)

**Modelo principal:** `gemini-2.5-flash`  
**Modelo de respaldo:** `gemini-2.0-flash` (se usa automáticamente si el principal falla)

**Configuración:**
```python
model_name = 'gemini-2.5-flash'
model = None

if GEMINI_API_KEY:
    try:
        model = genai.GenerativeModel(model_name)
        app_logger.info(f"✅ Modelo {model_name} inicializado correctamente")
    except Exception as e:
        # Intentar con gemini-2.0-flash como respaldo
        model_name = 'gemini-2.0-flash'
        model = genai.GenerativeModel(model_name)
```

**Características:**
- Modelo rápido y eficiente para respuestas de texto
- Optimizado para tareas conversacionales
- Bajo costo de tokens
- Respuesta rápida

### Estructura del Prompt Optimizado

**Ubicación:** `backend/main.py` (líneas 813-825)

El prompt se construye de forma optimizada para minimizar el consumo de tokens:

#### Componentes del Prompt

1. **SYSTEM_PROMPT** (constante)
   - Texto: "Asistente experto en viajes. Respuestas prácticas y concisas."
   - Tokens aproximados: ~10 tokens

2. **Instrucciones de personalidad** (Alex)
   - Texto: "Eres Alex, consultor de viajes. Responde con entusiasmo..."
   - Tokens aproximados: ~15 tokens

3. **Estructura de respuesta**
   - Texto: "**🏨 ALOJAMIENTO:** (recomendaciones con nombres en negrita)..."
   - Tokens aproximados: ~10 tokens

4. **Contexto adicional** (opcional)
   - Historial: Últimos 3 mensajes (limitado a 100-200 caracteres cada uno)
   - Clima: Información concisa del clima
   - Tokens aproximados: ~20-50 tokens (dependiendo del contexto)

5. **Pregunta del usuario**
   - Texto: La pregunta limpia del usuario (máximo 500 caracteres)
   - Tokens aproximados: ~50-125 tokens (dependiendo de la longitud)

**Total aproximado:** ~105-210 tokens por solicitud

#### Comparación con Versión Original

**Versión Original (antes de optimización):**
- Prompt verboso con múltiples instrucciones repetitivas
- Historial completo sin límites
- Instrucciones detalladas sobre formato
- **Tokens aproximados:** ~400-600 tokens

**Versión Optimizada (actual):**
- Prompt conciso con solo información esencial
- Historial limitado a últimos 3 mensajes
- Instrucciones mínimas pero efectivas
- **Tokens aproximados:** ~105-210 tokens

**Ahorro de tokens:** ~50-65% de reducción

### Optimizaciones Implementadas

#### 1. Prompt del Sistema Reducido

**Antes:**
```
Eres un asistente experto en planificación de viajes. Responde de manera amigable y útil...
[50+ líneas de instrucciones detalladas]
```

**Después:**
```
Asistente experto en viajes. Respuestas prácticas y concisas.
```

**Ahorro:** ~70% de tokens en el prompt base

#### 2. Historial Limitado

**Antes:**
- Todo el historial de conversaciones
- Sin límite de longitud
- Cada mensaje completo

**Después:**
- Solo últimos 3 mensajes
- Pregunta limitada a 100 caracteres
- Respuesta limitada a 200 caracteres

**Ahorro:** ~60-80% de tokens en historial

#### 3. Instrucciones Concisas

**Antes:**
- Múltiples párrafos explicando cada sección
- Repetición de instrucciones
- Ejemplos extensos

**Después:**
- Lista breve de secciones requeridas
- Formato mínimo pero claro
- Sin repeticiones

**Ahorro:** ~50% de tokens en instrucciones

### Ejemplo de Prompt Optimizado

```
Asistente experto en viajes. Respuestas prácticas y concisas.

Eres Alex, consultor de viajes. Responde con entusiasmo y estructura tu respuesta con estas secciones en negrita:
**🏨 ALOJAMIENTO:** (recomendaciones con nombres en negrita)
**🍽️ COMIDA LOCAL:** (recomendaciones con nombres en negrita)
**🎯 LUGARES IMPERDIBLES:** (atracciones con nombres en negrita)
**💡 CONSEJOS LOCALES:** (tips prácticos)
**💰 ESTIMACIÓN DE COSTOS:** (breakdown de costos)

Contexto previo:
- Usuario: Quiero viajar a París
- Alex: París es una ciudad increíble...

Clima en Paris: 8.5°C, Nublado

Pregunta: ¿Y qué tal el transporte allí?
```

**Tokens aproximados:** ~120 tokens

---

## Configuración de Logging

### Ubicación: `backend/main.py` (líneas 23-64)

### Configuración

**Nivel de logging:** `INFO`

**Handlers:**
1. **File Handler:** Escribe en `backend/logs/main.log`
2. **Console Handler:** Escribe en la salida estándar

**Formato:**
```
%(asctime)s - %(name)s - %(levelname)s - %(message)s
```

**Fecha:**
```
%Y-%m-%d %H:%M:%S
```

**Ejemplo de log:**
```
2025-11-28 14:30:20 - viajeia - INFO - ✅ GEMINI_API_KEY configurada correctamente
```

### Permisos del Directorio de Logs

**Directorio:** `backend/logs/`  
**Permisos:** `0o755` (rwxr-xr-x)  
**Archivo:** `backend/logs/main.log`

---

## Configuración de CORS

### Ubicación: `backend/main.py` (líneas 62-72)

### Orígenes Permitidos

```python
allowed_origins = [
    "http://localhost:3000",  # Vite dev server (puerto por defecto)
    "http://localhost:5173",  # Vite alternativa
]
```

**Propósito:** Permite que el frontend en desarrollo se comunique con el backend.

**Configuración:**
- `allow_credentials: True` - Permite cookies y headers de autenticación
- `allow_methods: ["*"]` - Permite todos los métodos HTTP
- `allow_headers: ["*"]` - Permite todos los headers

---

## Configuración del Servidor

### Comando de Inicio

**Desarrollo:**
```bash
python main.py
```

**Con auto-reload:**
```bash
uvicorn main:app --reload --port 8000
```

**Producción:**
```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

### Host y Puerto

- **Host:** `0.0.0.0` (escucha en todas las interfaces)
- **Puerto:** `8000` (desarrollo) o `$PORT` (producción)

---

## Resumen de Configuración

### Variables de Entorno Requeridas

| Variable | Requerida | Descripción |
|----------|-----------|-------------|
| `GEMINI_API_KEY` | ✅ Sí | API key de Google Gemini |
| `OPENWEATHER_API_KEY` | ❌ No | API key de OpenWeatherMap |
| `UNSPLASH_ACCESS_KEY` | ❌ No | API key de Unsplash |
| `PORT` | ❌ No | Puerto del servidor (default: 8000) |

### Constantes del Sistema

| Constante | Valor | Propósito |
|-----------|-------|-----------|
| `SYSTEM_PROMPT` | "Asistente experto en viajes..." | Prompt base para Gemini |
| `MAX_QUESTION_LENGTH` | 500 | Longitud máxima de pregunta |
| `MIN_QUESTION_LENGTH` | 10 | Longitud mínima de pregunta |

### Modelo de IA

| Configuración | Valor |
|---------------|-------|
| Modelo principal | `gemini-2.5-flash` |
| Modelo de respaldo | `gemini-2.0-flash` |
| Tokens por solicitud | ~105-210 tokens |
| Ahorro vs. versión original | ~50-65% |

---

## Notas Importantes

### Seguridad

- **NUNCA** subas el archivo `.env` a Git
- **NUNCA** hardcodees API keys en el código
- Usa variables de entorno siempre
- El archivo `.env` está en `.gitignore`

### Desarrollo vs. Producción

**Desarrollo:**
- Variables cargadas desde `backend/.env`
- Puerto fijo: 8000
- Logging en archivo y consola

**Producción:**
- Variables desde el sistema (Railway/Render)
- Puerto desde `$PORT`
- Logging según configuración del servidor

### Optimización de Tokens

El prompt optimizado reduce significativamente el consumo de tokens:
- **Versión original:** ~400-600 tokens
- **Versión optimizada:** ~105-210 tokens
- **Ahorro:** ~50-65%

Esto resulta en:
- Respuestas más rápidas
- Menor costo por solicitud
- Mejor rendimiento general

---

**Última actualización:** Noviembre 2024

