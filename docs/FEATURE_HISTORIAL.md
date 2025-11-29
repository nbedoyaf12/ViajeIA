# 📜 Especificación de Funcionalidad: Historial de Conversaciones

Documentación completa de la funcionalidad de historial de conversaciones para ViajeIA.

---

## 📋 Tabla de Contenidos

1. [Objetivo](#objetivo)
2. [Requisitos del Backend](#requisitos-del-backend)
3. [Requisitos del Frontend](#requisitos-del-frontend)
4. [Enfoque de Implementación](#enfoque-de-implementación)
5. [Estructura de Datos](#estructura-de-datos)
6. [Flujo de Datos](#flujo-de-datos)
7. [Consideraciones Futuras](#consideraciones-futuras)
8. [Casos de Uso](#casos-de-uso)
9. [Ejemplos de Implementación](#ejemplos-de-implementación)

---

## Objetivo

Permitir a los usuarios ver su historial de conversaciones con el asistente de viajes Alex, facilitando el acceso a recomendaciones y consultas anteriores sin necesidad de realizar nuevas búsquedas.

### Beneficios

- **Acceso rápido a información previa:** Los usuarios pueden revisar recomendaciones anteriores sin repetir preguntas
- **Continuidad de conversación:** Facilita el seguimiento de consultas relacionadas
- **Mejora de experiencia de usuario:** Reduce la necesidad de recordar detalles de conversaciones pasadas
- **Base para funcionalidades futuras:** Sienta las bases para búsqueda, filtrado y exportación de historial

---

## Requisitos del Backend

### Nuevo Endpoint: GET /api/historial

#### Descripción

Endpoint que devuelve las últimas 10 conversaciones del usuario en formato JSON, incluyendo pregunta, respuesta y marca de tiempo ISO 8601 para cada una.

#### Especificación Técnica

**Método:** `GET`  
**Ruta:** `/api/historial`  
**Autenticación:** No requerida (versión inicial)  
**Parámetros de Query:** Ninguno

#### Respuesta Exitosa (200 OK)

```json
{
  "historial": [
    {
      "id": "string (UUID o identificador único)",
      "pregunta": "string",
      "respuesta": "string",
      "timestamp": "string (ISO 8601)",
      "destino": "string (opcional, si se detectó)"
    }
  ],
  "total": "number",
  "limite": 10
}
```

##### Campos de Respuesta

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `historial` | array | Array de objetos de conversación, ordenado por timestamp descendente (más reciente primero) |
| `historial[].id` | string | Identificador único de la conversación (UUID o timestamp-based) |
| `historial[].pregunta` | string | La pregunta original del usuario |
| `historial[].respuesta` | string | La respuesta completa del asistente Alex |
| `historial[].timestamp` | string | Marca de tiempo en formato ISO 8601 (ej: "2024-11-28T14:30:00Z") |
| `historial[].destino` | string | Destino detectado en la pregunta (opcional, puede ser `null`) |
| `total` | number | Número total de conversaciones en el historial (máximo 10) |
| `limite` | number | Límite máximo de conversaciones almacenadas (10) |

##### Ejemplo de Respuesta Exitosa

```json
{
  "historial": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "pregunta": "Quiero viajar a París en diciembre, ¿qué me recomiendas?",
      "respuesta": "¡Hola! Soy Alex, tu consultor personal de viajes 🎒✈️\n\n**🏨 ALOJAMIENTO:**\n• **Hotel Le Marais** - Ubicado en el corazón de París...",
      "timestamp": "2024-11-28T14:30:00Z",
      "destino": "París"
    },
    {
      "id": "550e8400-e29b-41d4-a716-446655440001",
      "pregunta": "¿Y qué tal el transporte allí?",
      "respuesta": "El transporte en París es excelente...",
      "timestamp": "2024-11-28T14:35:00Z",
      "destino": "París"
    }
  ],
  "total": 2,
  "limite": 10
}
```

#### Respuesta de Error

##### 500 Internal Server Error

```json
{
  "detail": "Error al recuperar el historial"
}
```

*Este error se produce cuando hay un problema al acceder al almacenamiento en memoria.*

#### Códigos de Estado HTTP

| Código | Significado | Descripción |
|--------|-------------|-------------|
| `200 OK` | Éxito | El historial se recuperó correctamente |
| `500 Internal Server Error` | Error del servidor | Error al acceder al almacenamiento |

### Modificación del Endpoint POST /api/planificar

#### Cambios Requeridos

El endpoint `POST /api/planificar` debe modificarse para:

1. **Guardar automáticamente** cada conversación en el historial después de generar una respuesta exitosa
2. **Aplicar política FIFO** (First In, First Out) cuando el historial alcance 10 elementos
3. **Incluir timestamp ISO 8601** al momento de guardar
4. **Generar identificador único** para cada conversación

#### Estructura de Almacenamiento

```python
# Estructura en memoria (backend)
historial_global = [
    {
        "id": "uuid",
        "pregunta": "string",
        "respuesta": "string",
        "timestamp": "ISO 8601",
        "destino": "string (opcional)"
    }
]
```

---

## Requisitos del Frontend

### Nueva Sección "Historial"

#### Ubicación

La sección de historial debe aparecer **debajo del formulario principal** y **debajo del área de respuestas**, en una posición visible pero que no interfiera con el flujo principal de consulta.

#### Componentes Requeridos

##### 1. Botón "Ver Historial"

**Características:**
- **Texto:** "Ver Historial" o "📜 Ver Historial"
- **Ubicación:** Debajo del formulario principal, centrado o alineado a la izquierda
- **Estilo:** Botón secundario (no primario) para no competir con "Planificar mi viaje"
- **Estado:** 
  - Cuando el historial está vacío: botón deshabilitado o no visible
  - Cuando hay historial: botón habilitado

**Comportamiento:**
- Al hacer clic, muestra/oculta la sección de historial
- Si está oculto, se expande mostrando las conversaciones
- Si está visible, se colapsa ocultando el historial

##### 2. Visualización de Lista de Conversaciones

**Estructura Visual:**

```
┌─────────────────────────────────────────┐
│ 📜 Historial de Conversaciones          │
├─────────────────────────────────────────┤
│ ┌─────────────────────────────────────┐ │
│ │ París                               │ │
│ │ 28 Nov 2024, 14:30                 │ │
│ │ ─────────────────────────────────── │ │
│ │ P: Quiero viajar a París...        │ │
│ │ R: ¡Hola! Soy Alex...              │ │
│ │ [Ver más] [Copiar]                 │ │
│ └─────────────────────────────────────┘ │
│ ┌─────────────────────────────────────┐ │
│ │ París                               │ │
│ │ 28 Nov 2024, 14:35                 │ │
│ │ ─────────────────────────────────── │ │
│ │ P: ¿Y qué tal el transporte allí?   │ │
│ │ R: El transporte en París...       │ │
│ │ [Ver más] [Copiar]                 │ │
│ └─────────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

**Elementos por Conversación:**

1. **Destino (si está disponible):**
   - Mostrado en negrita o con un icono de ubicación
   - Si no hay destino, mostrar "Consulta general"

2. **Timestamp:**
   - Formato legible: "28 Nov 2024, 14:30"
   - O formato relativo: "Hace 2 horas" (opcional)

3. **Pregunta:**
   - Prefijo: "P: " o "Pregunta: "
   - Texto truncado a 100 caracteres con "..." si es más largo
   - Click para expandir/ver completa

4. **Respuesta:**
   - Prefijo: "R: " o "Respuesta: "
   - Texto truncado a 200 caracteres con "..." si es más largo
   - Click para expandir/ver completa

5. **Acciones:**
   - **"Ver más" / "Ver menos":** Expandir/colapsar conversación completa
   - **"Copiar":** Copiar la respuesta al portapapeles
   - **"Reutilizar":** (Opcional) Cargar la pregunta en el formulario para hacer una pregunta relacionada

**Estilo Visual:**
- Cada conversación en una tarjeta (card) con sombra sutil
- Espaciado adecuado entre conversaciones
- Colores consistentes con el diseño actual (azul y blanco)
- Animación suave al expandir/colapsar

##### 3. Estados de la Sección

**Estado Vacío:**
```
┌─────────────────────────────────────────┐
│ 📜 Historial de Conversaciones          │
├─────────────────────────────────────────┤
│                                         │
│   No hay conversaciones guardadas       │
│   Realiza tu primera consulta para      │
│   comenzar a construir tu historial     │
│                                         │
└─────────────────────────────────────────┘
```

**Estado Cargando:**
```
┌─────────────────────────────────────────┐
│ 📜 Historial de Conversaciones          │
├─────────────────────────────────────────┤
│                                         │
│   Cargando historial...                │
│                                         │
└─────────────────────────────────────────┘
```

**Estado con Datos:**
- Lista de conversaciones ordenadas por fecha (más reciente primero)
- Scroll si hay más de 3-4 conversaciones visibles

#### Integración con el Flujo Actual

1. **Después de una consulta exitosa:**
   - El historial se actualiza automáticamente (sin necesidad de recargar)
   - Se muestra una notificación sutil: "Conversación guardada en historial"

2. **Al hacer clic en "Ver Historial":**
   - Se realiza una petición `GET /api/historial`
   - Se muestra la lista de conversaciones
   - Si hay un error, se muestra un mensaje de error

3. **Persistencia:**
   - El historial se mantiene mientras el servidor esté activo
   - Al recargar la página, el historial se vuelve a cargar desde el backend

---

## Enfoque de Implementación

### Almacenamiento en Memoria (Backend)

#### Decisión de Diseño

**Versión Inicial:** Almacenamiento en memoria (lista en Python)  
**Razón:** Simplicidad y rapidez de implementación para la versión inicial

#### Estructura de Implementación

```python
# En backend/main.py

from datetime import datetime
from typing import List, Dict
import uuid

# Almacenamiento global en memoria
historial_conversaciones: List[Dict] = []
MAX_HISTORIAL = 10

def agregar_al_historial(pregunta: str, respuesta: str, destino: str = None):
    """
    Agrega una conversación al historial.
    Aplica política FIFO si el historial alcanza MAX_HISTORIAL.
    """
    conversacion = {
        "id": str(uuid.uuid4()),
        "pregunta": pregunta,
        "respuesta": respuesta,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "destino": destino
    }
    
    historial_conversaciones.append(conversacion)
    
    # Aplicar FIFO: eliminar el más antiguo si excede el límite
    if len(historial_conversaciones) > MAX_HISTORIAL:
        historial_conversaciones.pop(0)  # Eliminar el primero (más antiguo)
```

#### Guardado Automático

**Momento de Guardado:**
- Después de que `POST /api/planificar` genere una respuesta exitosa (200 OK)
- **Antes** de enviar la respuesta al cliente
- Solo se guarda si la respuesta fue exitosa (no se guardan errores)

**Flujo de Guardado:**

```
1. Usuario envía pregunta → POST /api/planificar
2. Backend procesa y genera respuesta exitosa
3. Backend extrae destino (si está disponible)
4. Backend llama a agregar_al_historial()
5. Backend envía respuesta al cliente
```

#### Política FIFO (First In, First Out)

**Comportamiento:**
- Cuando el historial tiene **menos de 10 elementos:** Se agrega la nueva conversación al final
- Cuando el historial tiene **exactamente 10 elementos:** 
  1. Se agrega la nueva conversación al final
  2. Se elimina la conversación más antigua (índice 0)
  3. El historial mantiene exactamente 10 elementos

**Ejemplo:**

```
Estado inicial: [Conv1, Conv2, ..., Conv10] (10 elementos)
Nueva conversación: Conv11

Proceso:
1. Agregar Conv11 → [Conv1, Conv2, ..., Conv10, Conv11] (11 elementos)
2. Eliminar Conv1 (más antiguo) → [Conv2, Conv3, ..., Conv11] (10 elementos)
```

#### Limitaciones del Almacenamiento en Memoria

**Limitaciones:**
- **Pérdida de datos al reiniciar:** El historial se pierde cuando el servidor se reinicia
- **No compartido entre instancias:** Si hay múltiples instancias del servidor, cada una tiene su propio historial
- **Sin persistencia:** No hay respaldo de los datos

**Ventajas:**
- **Simplicidad:** No requiere configuración de base de datos
- **Rapidez:** Acceso inmediato sin latencia de base de datos
- **Adecuado para MVP:** Perfecto para versiones iniciales y pruebas

---

## Estructura de Datos

### Modelo de Datos

#### Conversación Individual

```python
{
    "id": "550e8400-e29b-41d4-a716-446655440000",  # UUID v4
    "pregunta": "Quiero viajar a París en diciembre",
    "respuesta": "¡Hola! Soy Alex...",
    "timestamp": "2024-11-28T14:30:00Z",  # ISO 8601 UTC
    "destino": "París"  # Opcional, puede ser None
}
```

#### Respuesta del Endpoint GET /api/historial

```python
{
    "historial": [
        # Array de conversaciones (máximo 10)
    ],
    "total": 10,  # Número actual de conversaciones
    "limite": 10  # Límite máximo configurado
}
```

### Validación de Datos

#### Validaciones Requeridas

1. **ID:** Debe ser un UUID válido
2. **Pregunta:** No puede estar vacía, máximo 500 caracteres
3. **Respuesta:** No puede estar vacía
4. **Timestamp:** Debe estar en formato ISO 8601 válido
5. **Destino:** Opcional, puede ser `None` o string

---

## Flujo de Datos

### Flujo Completo

```
┌─────────────┐
│   Usuario   │
└──────┬──────┘
       │
       │ 1. Envía pregunta
       ▼
┌─────────────────┐
│  Frontend       │
│  (React)        │
└──────┬──────────┘
       │
       │ 2. POST /api/planificar
       ▼
┌─────────────────┐
│  Backend        │
│  (FastAPI)      │
└──────┬──────────┘
       │
       │ 3. Procesa con Gemini
       │ 4. Genera respuesta
       │
       │ 5. Guarda en historial
       │    (agregar_al_historial)
       │
       │ 6. Aplica FIFO si necesario
       │
       │ 7. Devuelve respuesta
       ▼
┌─────────────────┐
│  Frontend       │
│  (React)        │
└──────┬──────────┘
       │
       │ 8. Muestra respuesta
       │ 9. Actualiza UI (opcional)
       ▼
┌─────────────┐
│   Usuario   │
└─────────────┘

┌─────────────┐
│   Usuario   │
└──────┬──────┘
       │
       │ 10. Click "Ver Historial"
       ▼
┌─────────────────┐
│  Frontend       │
│  (React)        │
└──────┬──────────┘
       │
       │ 11. GET /api/historial
       ▼
┌─────────────────┐
│  Backend        │
│  (FastAPI)      │
└──────┬──────────┘
       │
       │ 12. Lee historial_conversaciones
       │ 13. Ordena por timestamp (desc)
       │ 14. Devuelve JSON
       ▼
┌─────────────────┐
│  Frontend       │
│  (React)        │
└──────┬──────────┘
       │
       │ 15. Renderiza lista
       ▼
┌─────────────┐
│   Usuario   │
└─────────────┘
```

### Secuencia Temporal

```
Tiempo 0: Usuario envía pregunta 1
  → POST /api/planificar
  → Guarda en historial [Conv1]

Tiempo 1: Usuario envía pregunta 2
  → POST /api/planificar
  → Guarda en historial [Conv1, Conv2]

...

Tiempo 9: Usuario envía pregunta 10
  → POST /api/planificar
  → Guarda en historial [Conv1, ..., Conv10] (10 elementos)

Tiempo 10: Usuario envía pregunta 11
  → POST /api/planificar
  → Guarda en historial [Conv1, ..., Conv10, Conv11] (11 elementos)
  → Aplica FIFO: elimina Conv1
  → Historial final: [Conv2, ..., Conv11] (10 elementos)

Tiempo 11: Usuario hace clic en "Ver Historial"
  → GET /api/historial
  → Devuelve [Conv2, ..., Conv11] ordenado por timestamp desc
```

---

## Consideraciones Futuras

### Migración a Base de Datos

#### Versión Futura: Base de Datos

**Motivos para migrar:**
- **Persistencia:** Los datos no se pierden al reiniciar el servidor
- **Escalabilidad:** Soporta múltiples instancias del servidor
- **Búsqueda y filtrado:** Permite búsquedas avanzadas en el historial
- **Historial por usuario:** Permite historiales individuales si se implementa autenticación

#### Opciones de Base de Datos

**Opción 1: SQLite (Recomendada para inicio)**
- Base de datos ligera, sin servidor separado
- Fácil de implementar y mantener
- Adecuada para desarrollo y producción pequeña

**Opción 2: PostgreSQL**
- Base de datos robusta y escalable
- Soporta búsquedas complejas
- Requiere servidor de base de datos

**Opción 3: MongoDB**
- Base de datos NoSQL
- Estructura flexible para conversaciones
- Adecuada si se planea almacenar datos no estructurados

#### Estructura de Tabla (SQL)

```sql
CREATE TABLE historial_conversaciones (
    id UUID PRIMARY KEY,
    pregunta TEXT NOT NULL,
    respuesta TEXT NOT NULL,
    timestamp TIMESTAMP NOT NULL,
    destino VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_timestamp ON historial_conversaciones(timestamp DESC);
CREATE INDEX idx_destino ON historial_conversaciones(destino);
```

#### Plan de Migración

1. **Fase 1 (Actual):** Almacenamiento en memoria
2. **Fase 2 (Futuro):** Migrar a SQLite con compatibilidad hacia atrás
3. **Fase 3 (Futuro):** Migrar a PostgreSQL si se requiere escalabilidad

### Funcionalidades Futuras

#### Búsqueda en Historial

- Búsqueda por texto en preguntas/respuestas
- Filtrado por destino
- Filtrado por rango de fechas

#### Exportación

- Exportar historial a PDF
- Exportar historial a JSON
- Compartir conversación específica

#### Historial por Usuario

- Si se implementa autenticación, cada usuario tendrá su propio historial
- Historial compartido entre dispositivos del mismo usuario

---

## Casos de Uso

### Caso de Uso 1: Usuario Consulta Historial Después de Varias Preguntas

**Actor:** Usuario  
**Precondición:** El usuario ha realizado al menos una consulta exitosa

**Flujo:**
1. Usuario ha realizado 5 consultas sobre diferentes destinos
2. Usuario hace clic en "Ver Historial"
3. Sistema muestra las 5 conversaciones ordenadas por fecha (más reciente primero)
4. Usuario puede expandir cada conversación para ver detalles completos

**Resultado Esperado:** Usuario puede ver todas sus conversaciones anteriores

---

### Caso de Uso 2: Historial Lleno (10 Conversaciones)

**Actor:** Usuario  
**Precondición:** El historial tiene exactamente 10 conversaciones

**Flujo:**
1. Usuario realiza una nueva consulta (11ª consulta)
2. Sistema guarda la nueva conversación
3. Sistema elimina automáticamente la conversación más antigua
4. Historial mantiene 10 conversaciones (las 10 más recientes)

**Resultado Esperado:** Historial siempre mantiene las 10 conversaciones más recientes

---

### Caso de Uso 3: Usuario Copia Respuesta del Historial

**Actor:** Usuario  
**Precondición:** Usuario está viendo el historial

**Flujo:**
1. Usuario expande una conversación del historial
2. Usuario hace clic en "Copiar"
3. Sistema copia la respuesta completa al portapapeles
4. Sistema muestra notificación: "Respuesta copiada al portapapeles"

**Resultado Esperado:** Usuario puede copiar y pegar la respuesta en otra aplicación

---

### Caso de Uso 4: Historial Vacío

**Actor:** Usuario  
**Precondición:** Usuario no ha realizado ninguna consulta o el servidor se reinició

**Flujo:**
1. Usuario hace clic en "Ver Historial"
2. Sistema muestra mensaje: "No hay conversaciones guardadas"
3. Botón "Ver Historial" puede estar deshabilitado o no visible

**Resultado Esperado:** Usuario entiende que no hay historial disponible

---

## Ejemplos de Implementación

### Backend: Endpoint GET /api/historial

```python
from fastapi import APIRouter, HTTPException
from typing import List, Dict
from datetime import datetime
import uuid

router = APIRouter()

# Almacenamiento global en memoria
historial_conversaciones: List[Dict] = []
MAX_HISTORIAL = 10

def agregar_al_historial(pregunta: str, respuesta: str, destino: str = None):
    """Agrega una conversación al historial con política FIFO."""
    conversacion = {
        "id": str(uuid.uuid4()),
        "pregunta": pregunta,
        "respuesta": respuesta,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "destino": destino
    }
    
    historial_conversaciones.append(conversacion)
    
    # Aplicar FIFO: eliminar el más antiguo si excede el límite
    if len(historial_conversaciones) > MAX_HISTORIAL:
        historial_conversaciones.pop(0)
    
    return conversacion

@app.get("/api/historial")
def obtener_historial():
    """Devuelve las últimas 10 conversaciones del historial."""
    try:
        # Ordenar por timestamp descendente (más reciente primero)
        historial_ordenado = sorted(
            historial_conversaciones,
            key=lambda x: x["timestamp"],
            reverse=True
        )
        
        return {
            "historial": historial_ordenado,
            "total": len(historial_ordenado),
            "limite": MAX_HISTORIAL
        }
    except Exception as e:
        app_logger.error(f"Error al recuperar historial: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error al recuperar el historial"
        )
```

### Backend: Modificación de POST /api/planificar

```python
@app.post("/api/planificar", response_model=RespuestaViaje)
def planificar_viaje(pregunta: PreguntaViaje, request: Request):
    # ... validaciones y procesamiento existente ...
    
    try:
        # ... generar respuesta con Gemini ...
        
        # Guardar en historial después de respuesta exitosa
        destino_extraido = extraer_destino(pregunta.pregunta)  # Función existente
        agregar_al_historial(
            pregunta=pregunta.pregunta,
            respuesta=respuesta_texto,
            destino=destino_extraido
        )
        app_logger.info(f"Conversación guardada en historial - Destino: {destino_extraido}")
        
        return RespuestaViaje(
            respuesta=respuesta_texto,
            status="ok",
            fotos=fotos,
            info_destino=info_destino
        )
    except Exception as e:
        # ... manejo de errores ...
```

### Frontend: Componente de Historial

```jsx
import React, { useState, useEffect } from 'react';
import axios from 'axios';

const Historial = () => {
  const [historial, setHistorial] = useState([]);
  const [mostrarHistorial, setMostrarHistorial] = useState(false);
  const [cargando, setCargando] = useState(false);
  const [expanded, setExpanded] = useState({});

  const cargarHistorial = async () => {
    setCargando(true);
    try {
      const response = await axios.get(`${API_URL}/api/historial`);
      setHistorial(response.data.historial || []);
    } catch (error) {
      console.error('Error al cargar historial:', error);
    } finally {
      setCargando(false);
    }
  };

  const toggleHistorial = () => {
    if (!mostrarHistorial) {
      cargarHistorial();
    }
    setMostrarHistorial(!mostrarHistorial);
  };

  const toggleExpandir = (id) => {
    setExpanded(prev => ({
      ...prev,
      [id]: !prev[id]
    }));
  };

  const copiarRespuesta = (respuesta) => {
    navigator.clipboard.writeText(respuesta);
    // Mostrar notificación de éxito
  };

  const formatearFecha = (timestamp) => {
    const fecha = new Date(timestamp);
    return fecha.toLocaleDateString('es-ES', {
      day: 'numeric',
      month: 'short',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  return (
    <div className="historial-section">
      <button 
        onClick={toggleHistorial}
        className="btn-ver-historial"
        disabled={historial.length === 0 && !mostrarHistorial}
      >
        📜 Ver Historial
      </button>

      {mostrarHistorial && (
        <div className="historial-container">
          <h3>Historial de Conversaciones</h3>
          
          {cargando ? (
            <p>Cargando historial...</p>
          ) : historial.length === 0 ? (
            <p>No hay conversaciones guardadas</p>
          ) : (
            <div className="historial-lista">
              {historial.map((conv) => (
                <div key={conv.id} className="conversacion-card">
                  <div className="conversacion-header">
                    <span className="destino">
                      {conv.destino || 'Consulta general'}
                    </span>
                    <span className="timestamp">
                      {formatearFecha(conv.timestamp)}
                    </span>
                  </div>
                  
                  <div className="conversacion-content">
                    <div className="pregunta">
                      <strong>P:</strong> {
                        expanded[conv.id] 
                          ? conv.pregunta 
                          : conv.pregunta.substring(0, 100) + '...'
                      }
                    </div>
                    
                    <div className="respuesta">
                      <strong>R:</strong> {
                        expanded[conv.id] 
                          ? conv.respuesta 
                          : conv.respuesta.substring(0, 200) + '...'
                      }
                    </div>
                  </div>
                  
                  <div className="conversacion-actions">
                    <button onClick={() => toggleExpandir(conv.id)}>
                      {expanded[conv.id] ? 'Ver menos' : 'Ver más'}
                    </button>
                    <button onClick={() => copiarRespuesta(conv.respuesta)}>
                      Copiar
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default Historial;
```

---

## Notas de Implementación

### Orden de Implementación Recomendado

1. **Backend:**
   - Implementar función `agregar_al_historial()`
   - Modificar `POST /api/planificar` para guardar automáticamente
   - Implementar endpoint `GET /api/historial`
   - Probar con casos de FIFO (más de 10 conversaciones)

2. **Frontend:**
   - Crear componente `Historial`
   - Agregar botón "Ver Historial" en la UI
   - Implementar visualización de lista
   - Agregar funcionalidad de expandir/colapsar
   - Implementar botón "Copiar"

3. **Integración:**
   - Conectar frontend con backend
   - Probar flujo completo
   - Ajustar estilos y UX

### Testing

#### Casos de Prueba

1. **Historial vacío:** Verificar que se muestra mensaje apropiado
2. **Agregar primera conversación:** Verificar que se guarda correctamente
3. **Agregar 10 conversaciones:** Verificar que todas se guardan
4. **Agregar 11ª conversación:** Verificar que se aplica FIFO correctamente
5. **Ordenamiento:** Verificar que las conversaciones están ordenadas por timestamp descendente
6. **Formato de fecha:** Verificar que el timestamp está en formato ISO 8601
7. **Destino opcional:** Verificar que funciona con y sin destino

---

**Última actualización:** Noviembre 2024  
**Versión:** 1.0  
**Estado:** Especificación completa - Lista para implementación

