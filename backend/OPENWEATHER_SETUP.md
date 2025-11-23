# Configuración de OpenWeatherMap API

## ¿Cómo obtener tu API Key gratuita?

OpenWeatherMap ofrece un plan gratuito que te permite hacer hasta 60 llamadas por minuto. Sigue estos pasos:

### Paso 1: Crear una cuenta

1. Ve a: https://openweathermap.org/api
2. Haz clic en **"Sign Up"** o **"Sign In"** si ya tienes cuenta
3. Completa el formulario de registro

### Paso 2: Obtener tu API Key

1. Una vez registrado, ve a: https://home.openweathermap.org/api_keys
2. Verás una sección llamada **"API keys"**
3. Haz clic en **"Create key"** o usa la key por defecto que aparece como `"Default"`
4. **Copia tu API key** (parece algo como: `abc123def456ghi789jkl012mno345pq`)

### Paso 3: Activar tu API Key

**IMPORTANTE:** La API key puede tardar entre 10 minutos y 2 horas en activarse. Ten paciencia.

### Paso 4: Configurar la API Key en el proyecto

Tienes **dos opciones**:

#### Opción 1: En el archivo `main.py` (rápido)

1. Abre `backend/main.py`
2. Busca la línea que dice:
   ```python
   OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "TU_API_KEY_AQUI")
   ```
3. Reemplaza `"TU_API_KEY_AQUI"` con tu API key:
   ```python
   OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "tu_api_key_real_aqui")
   ```

#### Opción 2: Variable de entorno (más seguro - recomendado)

1. Crea un archivo `.env` en la carpeta `backend/` (o en la raíz del proyecto):
   ```bash
   cd backend
   touch .env
   ```

2. Agrega tu API key al archivo `.env`:
   ```
   OPENWEATHER_API_KEY=tu_api_key_real_aqui
   ```

3. Actualiza `main.py` para usar `python-dotenv`:
   ```python
   from dotenv import load_dotenv
   load_dotenv()
   ```

### Paso 5: Instalar dependencias

Si no has instalado `requests` aún:

```bash
cd backend
source ../.venv/bin/activate
pip install -r requirements.txt
```

### Paso 6: Reiniciar el servidor

```bash
cd backend
source ../.venv/bin/activate
python main.py
```

## Cómo funciona

- Cuando un usuario pregunta sobre un destino, el sistema automáticamente:
  1. Extrae el nombre de la ciudad del contexto o la pregunta
  2. Consulta el clima actual en OpenWeatherMap
  3. Incluye la información del clima en la respuesta de Alex

## Información incluida

El clima incluye:
- 🌡️ **Temperatura actual** (en Celsius)
- 🌡️ **Sensación térmica** (temperatura percibida)
- ☁️ **Condiciones climáticas** (soleado, nublado, lluvia, etc.)
- 💧 **Humedad** (%)
- 💨 **Velocidad del viento** (km/h)

## Límites del plan gratuito

- **60 llamadas por minuto**
- **1,000,000 llamadas por mes**
- Más que suficiente para uso personal o desarrollo

## Solución de problemas

### Error: "Invalid API key"
- Asegúrate de haber copiado la API key correctamente
- Espera 10-60 minutos después de crearla (puede tardar en activarse)

### Error: "City not found"
- Verifica que el nombre de la ciudad esté correctamente escrito
- Intenta usar el nombre en inglés (ej: "Paris" en lugar de "París")

### No aparece información del clima
- Verifica que la API key esté configurada correctamente
- Revisa los logs del servidor para ver errores específicos

## Recursos

- Documentación: https://openweathermap.org/api
- Panel de control: https://home.openweathermap.org/
- Estado de la API: https://status.openweathermap.org/

