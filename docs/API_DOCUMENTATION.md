# 📚 Documentación de la API - ViajeIA

Documentación completa de los endpoints de la API de ViajeIA.

---

## 📋 Tabla de Contenidos

1. [Información General](#información-general)
2. [Endpoints](#endpoints)
   - [POST /api/planificar](#post-apiplanificar)
   - [GET /api/health](#get-apihealth)
3. [Códigos de Estado HTTP](#códigos-de-estado-http)
4. [Reglas de Validación](#reglas-de-validación)
5. [Ejemplos de Uso](#ejemplos-de-uso)

---

## Información General

### Base URL

**Desarrollo:**
```
http://localhost:8000
```

### Formato de Respuesta

Todas las respuestas se devuelven en formato JSON con codificación UTF-8.

### Headers Requeridos

```
Content-Type: application/json
```

---

## Endpoints

### POST /api/planificar

Planifica un viaje usando el asistente de IA Alex, que proporciona recomendaciones personalizadas sobre alojamiento, comida, lugares de interés, consejos locales y estimación de costos.

#### Descripción

Este endpoint procesa preguntas sobre viajes y devuelve recomendaciones detalladas generadas por Gemini AI. El asistente Alex puede recordar el contexto de conversaciones anteriores y proporciona información adicional como clima actual, fotos del destino, información de moneda y hora local.

#### URL

```
POST /api/planificar
```

#### Estructura del Cuerpo de la Solicitud

```json
{
  "pregunta": "string (requerido)",
  "historial": [
    {
      "pregunta": "string",
      "respuesta": "string"
    }
  ]
}
```

##### Campos

| Campo | Tipo | Requerido | Descripción |
|-------|------|-----------|-------------|
| `pregunta` | string | ✅ Sí | La pregunta o consulta del usuario sobre el viaje. Debe tener entre 10 y 500 caracteres después de limpiar espacios. **No se aplica truncamiento automático** - si excede 500 caracteres, se rechaza con error 400. |
| `historial` | array | ❌ No | Array de objetos con el historial de conversaciones anteriores. Cada objeto contiene `pregunta` y `respuesta`. Se consideran solo los últimos 3 mensajes del historial para optimizar el uso de tokens. |

##### Ejemplo de Solicitud

```json
{
  "pregunta": "Quiero viajar a París en diciembre, ¿qué me recomiendas?",
  "historial": [
    {
      "pregunta": "¿Cuál es el mejor momento para visitar París?",
      "respuesta": "La mejor época para visitar París es..."
    }
  ]
}
```

#### Respuesta Exitosa (200 OK)

```json
{
  "respuesta": "string",
  "fotos": [
    {
      "url": "string",
      "url_pequeña": "string",
      "url_grande": "string",
      "autor": "string",
      "descripcion": "string"
    }
  ],
  "info_destino": {
    "clima": {
      "ciudad": "string",
      "pais": "string",
      "temperatura": "number",
      "sensacion_termica": "number",
      "descripcion": "string",
      "humedad": "number",
      "viento": "number",
      "icono": "string"
    },
    "moneda": {
      "codigo": "string",
      "nombre": "string",
      "simbolo": "string",
      "cambio_usd": "number",
      "cambio_eur": "number"
    },
    "hora": {
      "hora_local": "string",
      "utc_offset": "string",
      "timezone": "string"
    }
  }
}
```

##### Campos de Respuesta

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `respuesta` | string | Respuesta del asistente Alex con recomendaciones estructuradas en secciones (Alojamiento, Comida Local, Lugares Imperdibles, Consejos Locales, Estimación de Costos). La respuesta está en formato Markdown con emojis y texto en negrita. |
| `fotos` | array | Array de hasta 3 fotos del destino obtenidas de Unsplash. Puede estar vacío si no se encontraron fotos o si la API key no está configurada. Cada foto incluye URLs en diferentes tamaños (regular, pequeña, grande), autor y descripción. |
| `info_destino` | object | Información adicional del destino. Puede ser `null` si no se pudo extraer el destino de la pregunta. Incluye clima, moneda y hora local cuando están disponibles. |
| `info_destino.clima` | object | Información del clima actual. Puede ser `null` si no se pudo obtener. |
| `info_destino.moneda` | object | Información de la moneda local. Puede ser `null` si no se pudo obtener. |
| `info_destino.hora` | object | Información de la hora local y timezone. Puede ser `null` si no se pudo obtener. |

##### Ejemplo de Respuesta Exitosa

```json
{
  "respuesta": "¡Hola! Soy Alex, tu consultor personal de viajes 🎒✈️\n\n**🏨 ALOJAMIENTO:**\n• **Hotel Le Marais** - Ubicado en el corazón de París...\n\n**🍽️ COMIDA LOCAL:**\n• **Le Comptoir du Relais** - Restaurante tradicional...\n\n**🎯 LUGARES IMPERDIBLES:**\n• **Torre Eiffel** - El símbolo de París...\n\n**💡 CONSEJOS LOCALES:**\n• En diciembre hace frío, lleva abrigo...\n\n**💰 ESTIMACIÓN DE COSTOS:**\n• Alojamiento: €80-150/noche...",
  "fotos": [
    {
      "url": "https://images.unsplash.com/photo-...",
      "url_pequeña": "https://images.unsplash.com/photo-...",
      "url_grande": "https://images.unsplash.com/photo-...",
      "autor": "John Doe",
      "descripcion": "Vista de París"
    }
  ],
  "info_destino": {
    "clima": {
      "ciudad": "Paris",
      "pais": "FR",
      "temperatura": 8.5,
      "sensacion_termica": 7.2,
      "descripcion": "Nublado",
      "humedad": 75,
      "viento": 12.5,
      "icono": "04d"
    },
    "moneda": {
      "codigo": "EUR",
      "nombre": "Euro",
      "simbolo": "€",
      "cambio_usd": 0.92,
      "cambio_eur": 1.0
    },
    "hora": {
      "hora_local": "2024-12-15T14:30:00",
      "utc_offset": "+01:00",
      "timezone": "Europe/Paris"
    }
  }
}
```

#### Códigos de Error

##### 400 Bad Request - Validación de Entrada

**Pregunta vacía o None:**
```json
{
  "detail": "Por favor, proporcione una pregunta válida."
}
```

**Pregunta solo contiene espacios en blanco:**
```json
{
  "detail": "Por favor, proporcione una pregunta válida."
}
```

**Pregunta demasiado corta:**
```json
{
  "detail": "Por favor, proporcione una pregunta válida. La pregunta debe tener al menos 10 caracteres."
}
```

**Pregunta demasiado larga:**
```json
{
  "detail": "Por favor, proporcione una pregunta válida. La pregunta no puede exceder 500 caracteres."
}
```

**Seguridad de Contenido (400):**
```json
{
  "detail": "Su pregunta contiene contenido que no podemos procesar. Por favor, reformule."
}
```
*Este error se produce cuando la pregunta viola las políticas de contenido de Gemini AI.*

##### 401 Unauthorized - Error de Autenticación

```json
{
  "detail": "Error de autenticación. Contacte al administrador."
}
```

*Este error se produce cuando:*
- La API key de Gemini es inválida o no autorizada
- La API key de OpenWeatherMap es inválida o no autorizada
- La API key de Unsplash es inválida o no autorizada

##### 429 Too Many Requests - Límite de Tasa

```json
{
  "detail": "Límite de solicitudes excedido. Intente de nuevo más tarde."
}
```

*Este error se produce cuando:*
- Se excede la cuota de la API de Gemini
- Se excede el límite de tasa de OpenWeatherMap
- Se excede el límite de tasa de Unsplash

##### 500 Internal Server Error

```json
{
  "detail": "Error al procesar tu solicitud con Gemini. Detalles: [mensaje de error]"
}
```

*Este error se produce cuando:*
- El modelo de Gemini no está disponible
- Ocurre un error inesperado al procesar la solicitud

---

### GET /api/health

Endpoint de monitoreo para verificar el estado de la API y la conexión con Gemini AI.

#### Descripción

Este endpoint permite verificar que la API esté funcionando correctamente y que la conexión con Gemini AI esté activa. Es útil para monitoreo de salud del servicio y diagnóstico de problemas.

#### URL

```
GET /api/health
```

#### Parámetros

No requiere parámetros.

#### Respuesta Exitosa (200 OK)

```json
{
  "status": "ok",
  "message": "API y Gemini funcionando correctamente",
  "modelo": "gemini-2.5-flash",
  "test_respuesta": "string"
}
```

##### Campos de Respuesta

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `status` | string | Estado de la API. Valores posibles: `"ok"` o `"error"` |
| `message` | string | Mensaje descriptivo del estado |
| `modelo` | string | Nombre del modelo de Gemini en uso |
| `test_respuesta` | string | Respuesta de prueba de Gemini (primeros 50 caracteres) |

##### Ejemplo de Respuesta Exitosa

```json
{
  "status": "ok",
  "message": "API y Gemini funcionando correctamente",
  "modelo": "gemini-2.5-flash",
  "test_respuesta": "¡Hola!"
}
```

#### Respuesta de Error (200 OK con status: "error")

```json
{
  "status": "error",
  "message": "Error al conectar con Gemini: [mensaje de error]"
}
```

##### Ejemplo de Respuesta de Error

```json
{
  "status": "error",
  "message": "Error al conectar con Gemini: Modelo no disponible"
}
```

---

## Códigos de Estado HTTP

| Código | Significado | Descripción |
|--------|-------------|-------------|
| 200 | OK | Solicitud exitosa |
| 400 | Bad Request | Error de validación o contenido bloqueado |
| 401 | Unauthorized | Error de autenticación (API key inválida) |
| 429 | Too Many Requests | Límite de tasa o cuota excedida |
| 500 | Internal Server Error | Error interno del servidor |

---

## Reglas de Validación

### Validación de Pregunta

#### Longitud Mínima
- **Mínimo:** 10 caracteres (después de limpiar espacios)
- **Comportamiento:** Si la pregunta tiene menos de 10 caracteres, se devuelve un error 400 con el mensaje: "Por favor, proporcione una pregunta válida. La pregunta debe tener al menos 10 caracteres."

#### Longitud Máxima
- **Máximo:** 500 caracteres (después de limpiar espacios)
- **Comportamiento:** Si la pregunta excede 500 caracteres, se devuelve un error 400 con el mensaje: "Por favor, proporcione una pregunta válida. La pregunta no puede exceder 500 caracteres."

#### Truncamiento Automático
- **No se aplica truncamiento automático.** La validación es estricta: si la pregunta excede el límite máximo (500 caracteres), se rechaza la solicitud con un error 400.
- **Comportamiento:** El sistema valida la longitud después de limpiar espacios y normalizar la entrada, pero no trunca automáticamente el texto.
- **Recomendación:** El cliente debe validar la longitud antes de enviar la solicitud o permitir que el usuario edite su pregunta para cumplir con los límites.

#### Limpieza de Entrada
Antes de validar la longitud, la pregunta se limpia automáticamente:
- Se eliminan espacios al inicio y final
- Se normalizan espacios múltiples a un solo espacio
- Se eliminan caracteres de control innecesarios

#### Validaciones Adicionales
- **Pregunta vacía o None:** Se rechaza con error 400
- **Solo espacios en blanco:** Se rechaza con error 400
- **Contenido bloqueado por políticas:** Se rechaza con error 400 (seguridad de contenido)

---

## Ejemplos de Uso

### Ejemplo 1: Solicitud Básica

**Request:**
```bash
curl -X POST "http://localhost:8000/api/planificar" \
  -H "Content-Type: application/json" \
  -d '{
    "pregunta": "Quiero viajar a Tokio en primavera, ¿qué me recomiendas?"
  }'
```

**Response (200 OK):**
```json
{
  "respuesta": "¡Hola! Soy Alex...",
  "fotos": [...],
  "info_destino": {...}
}
```

### Ejemplo 2: Solicitud con Historial

**Request:**
```bash
curl -X POST "http://localhost:8000/api/planificar" \
  -H "Content-Type: application/json" \
  -d '{
    "pregunta": "¿Y qué tal el transporte allí?",
    "historial": [
      {
        "pregunta": "Quiero viajar a Tokio",
        "respuesta": "Tokio es una ciudad increíble..."
      }
    ]
  }'
```

### Ejemplo 3: Verificar Estado de la API

**Request:**
```bash
curl -X GET "http://localhost:8000/api/health"
```

**Response (200 OK):**
```json
{
  "status": "ok",
  "message": "API y Gemini funcionando correctamente",
  "modelo": "gemini-2.5-flash",
  "test_respuesta": "¡Hola!"
}
```

### Ejemplo 4: Error de Validación

**Request:**
```bash
curl -X POST "http://localhost:8000/api/planificar" \
  -H "Content-Type: application/json" \
  -d '{
    "pregunta": "Hola"
  }'
```

**Response (400 Bad Request):**
```json
{
  "detail": "Por favor, proporcione una pregunta válida. La pregunta debe tener al menos 10 caracteres."
}
```

---

## Notas Importantes

### Monitoreo y Logging

- Todos los errores de autenticación (401) se registran como **CRÍTICOS** con la IP del cliente
- Todos los errores de límite de tasa (429) se registran como **WARNING** con la IP del cliente
- Todos los errores de seguridad de contenido (400) se registran como **WARNING** con la IP del cliente
- Las solicitudes válidas se registran como **INFO** con la IP del cliente y longitud de la pregunta

### Información Adicional

- **Clima:** Solo se obtiene si se puede extraer un destino de la pregunta
- **Fotos:** Solo se obtienen si se puede extraer un destino y la API key de Unsplash está configurada
- **Moneda y Hora:** Solo se obtienen si se puede determinar el código de país del destino

### Límites y Cuotas

- Las APIs externas (OpenWeatherMap, Unsplash, Gemini) tienen sus propios límites de tasa
- Si se excede cualquier límite, se devuelve un error 429
- Se recomienda implementar rate limiting en el cliente para evitar exceder los límites

---

**Última actualización:** Noviembre 2024

