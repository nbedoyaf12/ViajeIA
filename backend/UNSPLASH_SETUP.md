# Configuración de Unsplash API

## ¿Cómo obtener tu API Key gratuita?

Unsplash ofrece un plan gratuito generoso que te permite hacer hasta 50 llamadas por hora. Sigue estos pasos:

### Paso 1: Crear una cuenta

1. Ve a: https://unsplash.com/
2. Haz clic en **"Sign Up"** o **"Join"** en la esquina superior derecha
3. Completa el formulario de registro

### Paso 2: Crear una aplicación

1. Una vez registrado, ve a: https://unsplash.com/developers
2. Haz clic en **"Your apps"** o **"Register as a developer"**
3. Haz clic en **"New Application"**
4. Completa el formulario:
   - **Application name**: ViajeIA (o el nombre que prefieras)
   - **Description**: Asistente de viajes que muestra fotos de destinos
   - Acepta los términos de uso
5. Haz clic en **"Create application"**

### Paso 3: Obtener tu Access Key

1. Una vez creada la aplicación, verás tu **"Access Key"** (también llamada Client ID)
2. **Copia tu Access Key** (parece algo como: `abc123def456ghi789jkl012mno345pqrstuvwxyz`)

### Paso 4: Configurar la API Key en el proyecto

Tienes **dos opciones**:

#### Opción 1: En el archivo `main.py` (rápido)

1. Abre `backend/main.py`
2. Busca la línea que dice:
   ```python
   UNSPLASH_ACCESS_KEY = os.getenv("UNSPLASH_ACCESS_KEY", "TU_API_KEY_AQUI")
   ```
3. Reemplaza `"TU_API_KEY_AQUI"` con tu Access Key:
   ```python
   UNSPLASH_ACCESS_KEY = os.getenv("UNSPLASH_ACCESS_KEY", "tu_access_key_real_aqui")
   ```

#### Opción 2: Variable de entorno (más seguro - recomendado)

1. Crea un archivo `.env` en la carpeta `backend/`:
   ```bash
   cd backend
   touch .env
   ```

2. Agrega tu Access Key al archivo `.env`:
   ```
   UNSPLASH_ACCESS_KEY=tu_access_key_real_aqui
   ```

3. Si quieres usar python-dotenv, instálalo:
   ```bash
   pip install python-dotenv
   ```

4. Y actualiza `main.py` para cargar el .env:
   ```python
   from dotenv import load_dotenv
   load_dotenv()
   ```

### Paso 5: Reiniciar el servidor

```bash
cd backend
source ../.venv/bin/activate
python main.py
```

## Cómo funciona

- Cuando un usuario pregunta sobre un destino, el sistema automáticamente:
  1. Extrae el nombre del destino de la pregunta o contexto
  2. Busca 3 fotos hermosas del destino en Unsplash
  3. Muestra las fotos en la respuesta junto con la información de Alex

## Información de las fotos

Cada foto incluye:
- 📸 **Imagen de alta calidad** del destino
- 🎨 **Fotos populares y hermosas** seleccionadas automáticamente
- 📐 **Orientación horizontal** (landscape) para mejor visualización

## Límites del plan gratuito

- **50 llamadas por hora**
- **5,000 llamadas por mes**
- Más que suficiente para uso personal o desarrollo

## Ventajas de Unsplash

✅ Plan gratuito generoso
✅ Fotos de alta calidad
✅ Gran variedad de imágenes
✅ API simple y fácil de usar
✅ Fotos libres de derechos (con atribución automática)

## Solución de problemas

### Error: "Unauthorized" o 401
- Verifica que hayas copiado el Access Key correctamente
- Asegúrate de usar el "Access Key" (Client ID), no el "Secret Key"

### Error: "Rate limit exceeded"
- Has excedido el límite de 50 llamadas por hora
- Espera un poco antes de hacer más solicitudes

### No aparecen fotos
- Verifica que la API key esté configurada correctamente
- Revisa los logs del servidor para ver errores específicos
- Algunos destinos muy específicos o poco conocidos pueden no tener fotos

### Fotos no se cargan en el frontend
- Verifica que las URLs de las fotos estén correctas
- Revisa la consola del navegador para errores de CORS o carga

## Recursos

- Documentación: https://unsplash.com/documentation
- Dashboard: https://unsplash.com/developers
- API Reference: https://unsplash.com/documentation#search-photos
- Términos de uso: https://unsplash.com/api-terms

## Nota importante

Las fotos de Unsplash son gratuitas pero requieren atribución. El sistema incluye automáticamente la información del autor en los metadatos de las imágenes.

