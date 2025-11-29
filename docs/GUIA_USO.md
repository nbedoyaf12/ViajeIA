# 📖 Guía de Uso - Mejores Prácticas con Referencias de Documentación

Guía completa sobre cómo usar referencias de documentación en Cursor/Composer para optimizar el trabajo con IA y mantener un contexto preciso.

---

## 📋 Tabla de Contenidos

1. [Introducción](#introducción)
2. [Ventajas de Usar Referencias](#ventajas-de-usar-referencias)
3. [Cómo Referenciar Archivos](#cómo-referenciar-archivos)
4. [Flujo de Trabajo con Composer](#flujo-de-trabajo-con-composer)
5. [Mejores Prácticas](#mejores-prácticas)
6. [Ejemplos Prácticos](#ejemplos-prácticos)
7. [Estructura de Documentación Recomendada](#estructura-de-documentación-recomendada)

---

## Introducción

Cuando trabajas con Cursor y su función Composer, puedes referenciar archivos de documentación específicos en lugar de incluir todo el código del proyecto. Esto permite que la IA tenga acceso solo al contexto relevante, mejorando la precisión y reduciendo significativamente el consumo de tokens.

### ¿Qué son las Referencias?

Las referencias son una forma de indicarle a Cursor qué archivos o documentos debe considerar al responder tu pregunta. En lugar de analizar todo el proyecto, la IA se enfoca únicamente en la información que especificas.

**Sintaxis básica:**
- `@docs/nombre_archivo.md` - Referencia a un archivo de documentación
- `@archivo.py` - Referencia a un archivo de código
- `@carpeta/` - Referencia a una carpeta completa

---

## Ventajas de Usar Referencias

### 1. Reducción del 60-80% de Tokens

**Problema sin referencias:**
- Cursor analiza todo el proyecto (miles de líneas de código)
- Incluye archivos no relevantes
- Consume tokens innecesariamente

**Solución con referencias:**
- Solo se analiza la documentación específica
- Contexto limitado y relevante
- **Ahorro de tokens: 60-80%**

**Ejemplo:**
```
Sin referencias: ~50,000 tokens (todo el proyecto)
Con referencias: ~10,000 tokens (solo documentación relevante)
Ahorro: 80%
```

### 2. Contexto Más Preciso

**Ventajas:**
- La IA se enfoca en la información exacta que necesitas
- Respuestas más relevantes y específicas
- Menos confusión con código no relacionado
- Mejor comprensión de la arquitectura y APIs

**Ejemplo práctico:**
```
Pregunta: "¿Cómo funciona el endpoint /api/planificar?"

Sin referencias: 
- La IA busca en todo el código
- Puede confundirse con otros endpoints
- Respuesta genérica o incompleta

Con @docs/API_DOCUMENTATION.md:
- La IA lee solo la documentación del endpoint
- Respuesta precisa y completa
- Incluye ejemplos y casos de error
```

### 3. Documentación Siempre Actualizada

**Ventajas:**
- La documentación es la fuente de verdad
- No depende del código que puede cambiar
- Facilita la actualización centralizada
- Evita desincronización entre código y documentación

**Flujo recomendado:**
```
1. Actualizar código
2. Actualizar documentación correspondiente
3. Referenciar documentación en preguntas
4. La IA siempre usa la versión más reciente
```

### 4. Fácil Mantenimiento

**Ventajas:**
- Documentación organizada en un solo lugar
- Fácil de encontrar y actualizar
- Estructura clara y navegable
- Reutilizable en múltiples contextos

**Estructura recomendada:**
```
docs/
├── API_DOCUMENTATION.md      # Documentación de endpoints
├── ARQUITECTURA.md            # Arquitectura del sistema
├── CONFIGURACION.md           # Configuración y variables
├── FEATURE_HISTORIAL.md      # Especificaciones de features
└── GUIA_USO.md               # Esta guía
```

---

## Cómo Referenciar Archivos

### Referenciar un Solo Archivo

**Sintaxis:**
```
@docs/nombre_archivo.md
```

**Ejemplos:**
```
@docs/API_DOCUMENTATION.md
@docs/ARQUITECTURA.md
@docs/CONFIGURACION.md
```

**Cuándo usar:**
- Preguntas sobre un tema específico
- Necesitas información de un solo documento
- Quieres contexto limitado y preciso

**Ejemplo de pregunta:**
```
@docs/API_DOCUMENTATION.md ¿Cómo funciona el endpoint /api/planificar?
```

### Referenciar Múltiples Archivos

**Sintaxis:**
```
@docs/archivo1.md @docs/archivo2.md @docs/archivo3.md
```

**Ejemplos:**
```
@docs/API_DOCUMENTATION.md @docs/ARQUITECTURA.md
@docs/CONFIGURACION.md @docs/API_DOCUMENTATION.md
@docs/ARQUITECTURA.md @docs/FEATURE_HISTORIAL.md
```

**Cuándo usar:**
- Preguntas que requieren contexto de múltiples áreas
- Necesitas entender la relación entre componentes
- Implementación que involucra varias partes del sistema

**Ejemplo de pregunta:**
```
@docs/API_DOCUMENTATION.md @docs/ARQUITECTURA.md 
¿Cómo se integra el endpoint /api/planificar con la arquitectura del sistema?
```

### Referenciar Archivos de Código

**Sintaxis:**
```
@ruta/al/archivo.py
@ruta/al/archivo.jsx
```

**Ejemplos:**
```
@backend/main.py
@frontend/src/App.jsx
@backend/main.py @frontend/src/App.jsx
```

**Cuándo usar:**
- Necesitas entender la implementación específica
- Quieres modificar código existente
- Necesitas ver ejemplos de código real

**Ejemplo de pregunta:**
```
@backend/main.py ¿Cómo se valida la entrada en el endpoint /api/planificar?
```

### Referenciar Carpetas Completas

**Sintaxis:**
```
@docs/
@backend/
@frontend/src/
```

**Cuándo usar:**
- Necesitas contexto amplio de un área
- Exploración inicial de un módulo
- Búsqueda de patrones en múltiples archivos

**⚠️ Nota:** Referenciar carpetas completas puede consumir muchos tokens. Úsalo solo cuando sea necesario.

---

## Flujo de Trabajo con Composer

### Paso 1: Abrir Composer

**Atajos de teclado:**
- **macOS:** `Cmd + I`
- **Windows/Linux:** `Ctrl + I`

O haz clic en el botón "Composer" en la barra lateral de Cursor.

### Paso 2: Escribir Referencias

Escribe las referencias al inicio de tu mensaje, antes de la pregunta:

```
@docs/API_DOCUMENTATION.md
```

O múltiples referencias:

```
@docs/API_DOCUMENTATION.md @docs/ARQUITECTURA.md
```

### Paso 3: Hacer tu Pregunta

Después de las referencias, escribe tu pregunta o solicitud:

```
@docs/API_DOCUMENTATION.md
¿Cómo funciona el endpoint /api/planificar?
```

### Paso 4: Cursor Usa Solo el Contexto Especificado

Cursor:
1. Lee solo los archivos referenciados
2. Analiza el contexto relevante
3. Genera una respuesta basada en esa información
4. Ignora el resto del proyecto

**Resultado:**
- Respuesta más precisa
- Menor consumo de tokens
- Tiempo de respuesta más rápido

---

## Mejores Prácticas

### 1. Documentar APIs y Arquitectura

**¿Por qué?**
- Las APIs cambian con frecuencia
- La arquitectura es compleja de entender
- Facilita la colaboración en equipo

**Qué documentar:**
- **Endpoints:** Métodos, parámetros, respuestas, errores
- **Arquitectura:** Flujo de datos, componentes, tecnologías
- **Configuración:** Variables de entorno, constantes, modelos
- **Features:** Especificaciones, requisitos, implementación

**Ejemplo de estructura:**
```markdown
# API_DOCUMENTATION.md

## POST /api/planificar
- Descripción
- Request body
- Response structure
- Error codes
- Ejemplos
```

### 2. Mantener la Documentación Actualizada

**Regla de oro:**
> "Si cambias el código, actualiza la documentación"

**Flujo recomendado:**
1. **Antes de cambiar código:**
   - Revisa la documentación existente
   - Identifica qué necesita actualizarse

2. **Durante el cambio:**
   - Actualiza la documentación en paralelo
   - No dejes la documentación para después

3. **Después del cambio:**
   - Verifica que la documentación refleje el código actual
   - Prueba que las referencias funcionan correctamente

**Checklist de actualización:**
- [ ] Endpoints documentados
- [ ] Ejemplos actualizados
- [ ] Códigos de error correctos
- [ ] Estructuras de datos actualizadas
- [ ] Configuración documentada

### 3. Usar una Estructura Clara

**Principios:**
- **Organización lógica:** Agrupa información relacionada
- **Navegación fácil:** Tabla de contenidos, secciones claras
- **Nombres descriptivos:** Archivos con nombres que indiquen su contenido
- **Jerarquía clara:** Títulos, subtítulos, listas

**Estructura recomendada para cada documento:**
```markdown
# Título del Documento

## 📋 Tabla de Contenidos

1. [Sección 1](#sección-1)
2. [Sección 2](#sección-2)

## Sección 1

Contenido...

## Sección 2

Contenido...
```

**Nomenclatura de archivos:**
```
✅ BUENO:
- API_DOCUMENTATION.md
- ARQUITECTURA.md
- CONFIGURACION.md
- FEATURE_HISTORIAL.md

❌ EVITAR:
- doc1.md
- api.md (muy genérico)
- readme2.md
```

### 4. Incluir Ejemplos de Código

**¿Por qué incluir ejemplos?**
- Clarifican conceptos abstractos
- Muestran uso práctico
- Facilitan la implementación
- Reducen ambigüedades

**Tipos de ejemplos útiles:**

#### Ejemplos de Solicitudes HTTP
```markdown
### Ejemplo de Solicitud

```bash
curl -X POST "http://localhost:8000/api/planificar" \
  -H "Content-Type: application/json" \
  -d '{
    "pregunta": "Quiero viajar a París"
  }'
```
```

#### Ejemplos de Respuestas
```markdown
### Ejemplo de Respuesta

```json
{
  "respuesta": "¡Hola! Soy Alex...",
  "status": "success",
  "fotos": [...]
}
```
```

#### Ejemplos de Código
```markdown
### Ejemplo de Implementación

```python
@app.post("/api/planificar")
def planificar_viaje(pregunta: PreguntaViaje):
    # Validación
    if len(pregunta.pregunta) < 10:
        raise HTTPException(400, "Pregunta muy corta")
    
    # Procesamiento
    respuesta = model.generate_content(prompt)
    return respuesta
```
```

#### Ejemplos de Uso
```markdown
### Casos de Uso

**Caso 1: Consulta básica**
1. Usuario envía pregunta
2. Sistema valida entrada
3. Genera respuesta con Gemini
4. Devuelve recomendaciones
```

### 5. Documentar Errores y Casos Especiales

**Qué documentar:**
- Todos los códigos de error posibles
- Mensajes de error específicos
- Condiciones que causan errores
- Soluciones o workarounds

**Ejemplo:**
```markdown
#### Códigos de Error

##### 400 Bad Request
```json
{
  "detail": "Por favor, proporcione una pregunta válida."
}
```
*Se produce cuando la pregunta es vacía o excede 500 caracteres.*

##### 401 Unauthorized
```json
{
  "detail": "Error de autenticación. Contacte al administrador."
}
```
*Se produce cuando la API key es inválida.*
```

### 6. Mantener Consistencia

**Principios:**
- **Formato uniforme:** Mismo estilo en todos los documentos
- **Terminología consistente:** Usa los mismos términos
- **Estructura similar:** Misma organización en documentos relacionados
- **Referencias cruzadas:** Enlaza documentos relacionados

**Ejemplo de consistencia:**
```markdown
# En todos los documentos de API:

## Endpoints
### POST /api/endpoint
#### Descripción
#### Request Body
#### Response
#### Error Codes
```

---

## Ejemplos Prácticos

### Ejemplo 1: Pregunta sobre un Endpoint

**Pregunta:**
```
@docs/API_DOCUMENTATION.md
¿Cómo funciona el endpoint /api/planificar?
```

**Ventajas:**
- Cursor lee solo la documentación del endpoint
- Respuesta precisa con ejemplos y casos de error
- No analiza código innecesario
- Ahorro de ~70% de tokens

### Ejemplo 2: Pregunta sobre Arquitectura

**Pregunta:**
```
@docs/ARQUITECTURA.md
¿Cuál es el flujo de datos cuando un usuario hace una pregunta?
```

**Ventajas:**
- Contexto enfocado en arquitectura
- Diagramas y explicaciones claras
- No se distrae con detalles de implementación
- Respuesta estructurada y completa

### Ejemplo 3: Pregunta sobre Configuración

**Pregunta:**
```
@docs/CONFIGURACION.md
¿Qué variables de entorno necesito configurar?
```

**Ventajas:**
- Información de configuración centralizada
- Lista completa de variables
- Ejemplos de valores
- Instrucciones claras

### Ejemplo 4: Pregunta que Requiere Múltiples Contextos

**Pregunta:**
```
@docs/API_DOCUMENTATION.md @docs/ARQUITECTURA.md
¿Cómo se integra el endpoint /api/planificar con la arquitectura del sistema?
```

**Ventajas:**
- Contexto completo de API y arquitectura
- Respuesta que conecta ambos aspectos
- Entendimiento integral del sistema
- Aún más eficiente que analizar todo el código

### Ejemplo 5: Implementación de una Feature

**Pregunta:**
```
@docs/FEATURE_HISTORIAL.md
Implementa el endpoint GET /api/historial según las especificaciones
```

**Ventajas:**
- Especificaciones completas en un solo lugar
- Implementación precisa según requisitos
- Incluye ejemplos de código
- Estructura de datos clara

---

## Estructura de Documentación Recomendada

### Para Proyectos de Software

```
docs/
├── README.md                    # Visión general del proyecto
├── API_DOCUMENTATION.md        # Documentación completa de APIs
├── ARQUITECTURA.md              # Arquitectura del sistema
├── CONFIGURACION.md             # Variables de entorno, constantes
├── FEATURE_[nombre].md          # Especificaciones de features
├── GUIA_USO.md                  # Guías de uso (esta guía)
├── DEPLOYMENT.md                # Guías de despliegue (opcional)
└── TROUBLESHOOTING.md           # Solución de problemas (opcional)
```

### Para Cada Documento de API

```markdown
# 📚 Documentación de la API - [Nombre del Proyecto]

## 📋 Tabla de Contenidos
1. [Información General](#información-general)
2. [Endpoints](#endpoints)
3. [Códigos de Estado HTTP](#códigos-de-estado-http)
4. [Ejemplos de Uso](#ejemplos-de-uso)

## Información General
- Base URL
- Formato de respuesta
- Headers requeridos

## Endpoints

### POST /api/endpoint
#### Descripción
#### Request Body
#### Response
#### Error Codes
#### Ejemplos

## Códigos de Estado HTTP
| Código | Significado | Descripción |
|--------|-------------|-------------|
| 200 | OK | Solicitud exitosa |
| 400 | Bad Request | Error de validación |
| 401 | Unauthorized | Error de autenticación |
| 429 | Too Many Requests | Límite de tasa |
| 500 | Internal Server Error | Error del servidor |

## Ejemplos de Uso
[Ejemplos con curl, código, etc.]
```

### Para Documentos de Arquitectura

```markdown
# 🏛️ Arquitectura del Proyecto

## 📋 Tabla de Contenidos
1. [Estructura del Proyecto](#estructura-del-proyecto)
2. [Flujo de Datos](#flujo-de-datos)
3. [Tecnologías Utilizadas](#tecnologías-utilizadas)

## Estructura del Proyecto
[Árbol de directorios]

## Flujo de Datos
[Diagramas o descripciones del flujo]

## Tecnologías Utilizadas
[Backend, Frontend, APIs externas, etc.]
```

### Para Documentos de Configuración

```markdown
# ⚙️ Configuración del Proyecto

## 📋 Tabla de Contenidos
1. [Variables de Entorno](#variables-de-entorno)
2. [Constantes del Sistema](#constantes-del-sistema)
3. [Configuración del Modelo de IA](#configuración-del-modelo-de-ia)

## Variables de Entorno
[Descripción de cada variable]

## Constantes del Sistema
[Constantes y sus valores]

## Configuración del Modelo de IA
[Configuración específica del modelo]
```

---

## Checklist de Mejores Prácticas

### Al Crear Documentación

- [ ] Usar estructura clara con tabla de contenidos
- [ ] Incluir ejemplos de código
- [ ] Documentar todos los casos de error
- [ ] Usar nombres descriptivos para archivos
- [ ] Mantener formato consistente
- [ ] Incluir diagramas cuando sea útil
- [ ] Agregar referencias cruzadas

### Al Hacer Preguntas en Composer

- [ ] Abrir Composer con `Cmd+I` (macOS) o `Ctrl+I` (Windows/Linux)
- [ ] Referenciar documentos específicos con `@docs/`
- [ ] Usar múltiples referencias cuando sea necesario
- [ ] Hacer preguntas claras y específicas
- [ ] Verificar que las referencias existen
- [ ] Revisar la respuesta para confirmar precisión

### Al Mantener Documentación

- [ ] Actualizar documentación cuando cambia el código
- [ ] Verificar que los ejemplos siguen funcionando
- [ ] Revisar referencias cruzadas
- [ ] Mantener consistencia en formato
- [ ] Actualizar tabla de contenidos si cambia la estructura
- [ ] Revisar periódicamente la precisión

---

## Comparación: Con vs Sin Referencias

### Sin Referencias

**Ejemplo de pregunta:**
```
¿Cómo funciona el endpoint /api/planificar?
```

**Lo que hace Cursor:**
1. Analiza TODO el proyecto (backend, frontend, docs, etc.)
2. Busca en miles de líneas de código
3. Intenta encontrar información relevante
4. Puede confundirse con código similar

**Resultado:**
- ⏱️ Tiempo: ~30-60 segundos
- 💰 Tokens: ~50,000 tokens
- 🎯 Precisión: Variable (puede incluir información no relevante)
- 📊 Calidad: Respuesta genérica o incompleta

### Con Referencias

**Ejemplo de pregunta:**
```
@docs/API_DOCUMENTATION.md
¿Cómo funciona el endpoint /api/planificar?
```

**Lo que hace Cursor:**
1. Lee solo `docs/API_DOCUMENTATION.md`
2. Encuentra la sección del endpoint
3. Usa información precisa y actualizada
4. Genera respuesta basada en documentación oficial

**Resultado:**
- ⏱️ Tiempo: ~5-10 segundos
- 💰 Tokens: ~10,000 tokens (80% de ahorro)
- 🎯 Precisión: Alta (solo información relevante)
- 📊 Calidad: Respuesta completa y precisa

---

## Consejos Avanzados

### 1. Combinar Referencias de Documentación y Código

**Cuándo usar:**
- Necesitas entender tanto la especificación como la implementación
- Quieres verificar que el código sigue la documentación
- Estás depurando un problema

**Ejemplo:**
```
@docs/API_DOCUMENTATION.md @backend/main.py
¿El código del endpoint /api/planificar sigue la documentación?
```

### 2. Crear Referencias Específicas para Features

**Estrategia:**
- Un documento por feature importante
- Incluye especificaciones completas
- Facilita implementación y mantenimiento

**Ejemplo:**
```
@docs/FEATURE_HISTORIAL.md
Implementa la funcionalidad de historial según las especificaciones
```

### 3. Usar Referencias para Onboarding

**Para nuevos desarrolladores:**
```
@docs/ARQUITECTURA.md @docs/API_DOCUMENTATION.md @docs/CONFIGURACION.md
Explícame cómo funciona este proyecto
```

### 4. Mantener un Índice de Documentación

**Crear `docs/README.md`:**
```markdown
# Documentación del Proyecto

## 📚 Índice de Documentación

- [API_DOCUMENTATION.md](./API_DOCUMENTATION.md) - Documentación completa de endpoints
- [ARQUITECTURA.md](./ARQUITECTURA.md) - Arquitectura del sistema
- [CONFIGURACION.md](./CONFIGURACION.md) - Configuración y variables
- [FEATURE_HISTORIAL.md](./FEATURE_HISTORIAL.md) - Especificaciones del historial
- [GUIA_USO.md](./GUIA_USO.md) - Guía de uso y mejores prácticas

## 🚀 Inicio Rápido

Para entender el proyecto, lee en este orden:
1. ARQUITECTURA.md
2. CONFIGURACION.md
3. API_DOCUMENTATION.md
```

---

## Resumen

### Ventajas Clave

✅ **Reducción de 60-80% de tokens** - Solo analiza lo necesario  
✅ **Contexto más preciso** - Respuestas relevantes y específicas  
✅ **Documentación siempre actualizada** - Fuente de verdad centralizada  
✅ **Fácil mantenimiento** - Estructura clara y organizada  

### Flujo de Trabajo

1. **Abrir Composer:** `Cmd+I` (macOS) o `Ctrl+I` (Windows/Linux)
2. **Escribir referencias:** `@docs/nombre_archivo.md`
3. **Hacer pregunta:** Pregunta clara y específica
4. **Cursor usa solo el contexto especificado**

### Mejores Prácticas

- ✅ Documentar APIs y arquitectura
- ✅ Mantener documentación actualizada
- ✅ Usar estructura clara
- ✅ Incluir ejemplos de código
- ✅ Documentar errores y casos especiales
- ✅ Mantener consistencia

---

**Última actualización:** Noviembre 2024  
**Versión:** 1.0

