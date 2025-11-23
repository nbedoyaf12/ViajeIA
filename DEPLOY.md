# 🚀 Guía de Despliegue de ViajeIA

Esta guía te ayudará a desplegar ViajeIA en internet de forma gratuita.

## 📋 Requisitos Previos

1. Cuenta en GitHub (gratis)
2. Cuenta en Vercel (gratis) - [vercel.com](https://vercel.com)
3. Cuenta en Railway o Render (gratis) para el backend

---

## 🎯 Paso 1: Preparar el Código para Producción

### 1.1 Crear archivo de configuración de API

El frontend ya está configurado para usar variables de entorno. Necesitas crear un archivo `.env` en la carpeta `frontend/`:

```bash
cd frontend
```

Crea un archivo `.env` con:
```
VITE_API_URL=http://localhost:8000
```

Este archivo se usará en desarrollo. En producción, Vercel usará las variables de entorno que configures.

---

## 🐍 Paso 2: Desplegar el Backend (Python/FastAPI)

Vercel puede ser complicado para backends Python. Te recomiendo usar **Railway** o **Render** (ambos gratuitos).

### Opción A: Railway (Recomendado) 🚂

1. **Crear cuenta en Railway:**
   - Ve a [railway.app](https://railway.app)
   - Inicia sesión con GitHub

2. **Crear nuevo proyecto:**
   - Click en "New Project"
   - Selecciona "Deploy from GitHub repo"
   - Conecta tu repositorio de GitHub

3. **Configurar el proyecto:**
   - Railway detectará automáticamente que es Python
   - En "Settings" → "Build Command", deja vacío (Railway lo detecta automáticamente)
   - En "Start Command", pon: `cd backend && python -m uvicorn main:app --host 0.0.0.0 --port $PORT`

4. **Configurar variables de entorno:**
   - Ve a "Variables" en Railway
   - Agrega estas variables:
     ```
     GEMINI_API_KEY=AIzaSyB1I8S8fk1uiyjEu5QINAr3u_UxWeXKMak
     OPENWEATHER_API_KEY=156d60b892f1ff6169d0ca013b499ea8
     UNSPLASH_ACCESS_KEY=gBK6oKE8NxyOyypl6KiyolaJ2zE2uY6za0hIGYL7ErY
     PORT=8000
     ```

5. **Obtener la URL del backend:**
   - En Railway, ve a "Settings" → "Domains"
   - Railway te dará una URL como: `https://tu-proyecto.railway.app`
   - **Copia esta URL**, la necesitarás para el frontend

### Opción B: Render 🎨

1. **Crear cuenta en Render:**
   - Ve a [render.com](https://render.com)
   - Inicia sesión con GitHub

2. **Crear nuevo Web Service:**
   - Click en "New" → "Web Service"
   - Conecta tu repositorio de GitHub
   - Selecciona el repositorio de ViajeIA

3. **Configurar el servicio:**
   - **Name:** `viajeia-backend`
   - **Environment:** `Python 3`
   - **Build Command:** `cd backend && pip install -r requirements.txt`
   - **Start Command:** `cd backend && python -m uvicorn main:app --host 0.0.0.0 --port $PORT`

4. **Configurar variables de entorno:**
   - En "Environment Variables", agrega:
     ```
     GEMINI_API_KEY=AIzaSyB1I8S8fk1uiyjEu5QINAr3u_UxWeXKMak
     OPENWEATHER_API_KEY=156d60b892f1ff6169d0ca013b499ea8
     UNSPLASH_ACCESS_KEY=gBK6oKE8NxyOyypl6KiyolaJ2zE2uY6za0hIGYL7ErY
     ```

5. **Obtener la URL:**
   - Render te dará una URL como: `https://viajeia-backend.onrender.com`
   - **Copia esta URL**

---

## ⚛️ Paso 3: Desplegar el Frontend en Vercel

### 3.1 Subir código a GitHub

1. **Inicializar Git (si no lo has hecho):**
   ```bash
   cd /Users/nataliabedoya/Documents/Estudio/Proyectos/ia-uniandes/actividades/ViajeIA
   git init
   git add .
   git commit -m "Initial commit"
   ```

2. **Crear repositorio en GitHub:**
   - Ve a [github.com](https://github.com)
   - Click en "New repository"
   - Nombre: `viajeia` (o el que prefieras)
   - **NO** marques "Initialize with README"
   - Click en "Create repository"

3. **Conectar y subir:**
   ```bash
   git remote add origin https://github.com/TU_USUARIO/viajeia.git
   git branch -M main
   git push -u origin main
   ```
   (Reemplaza `TU_USUARIO` con tu usuario de GitHub)

### 3.2 Desplegar en Vercel

1. **Crear cuenta en Vercel:**
   - Ve a [vercel.com](https://vercel.com)
   - Click en "Sign Up"
   - Inicia sesión con GitHub

2. **Importar proyecto:**
   - Click en "Add New..." → "Project"
   - Selecciona tu repositorio `viajeia`
   - Vercel detectará automáticamente que es un proyecto Vite

3. **Configurar el proyecto:**
   - **Framework Preset:** Vite (debería detectarse automáticamente)
   - **Root Directory:** `frontend` (IMPORTANTE: cambia esto)
   - **Build Command:** `npm run build` (ya está configurado)
   - **Output Directory:** `dist` (ya está configurado)

4. **Configurar variables de entorno:**
   - En "Environment Variables", agrega:
     ```
     VITE_API_URL=https://tu-backend.railway.app
     ```
     (O la URL de Render si usaste esa opción)

5. **Desplegar:**
   - Click en "Deploy"
   - Espera 1-2 minutos
   - ¡Listo! Vercel te dará una URL como: `https://viajeia.vercel.app`

---

## 🔧 Paso 4: Actualizar CORS en el Backend

Necesitas actualizar el backend para permitir peticiones desde tu dominio de Vercel.

### 4.1 Actualizar main.py

Abre `backend/main.py` y actualiza la configuración de CORS:

```python
# Configurar CORS para permitir peticiones del frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        "https://viajeia.vercel.app",  # Tu URL de Vercel
        "https://*.vercel.app"  # Permite todos los subdominios de Vercel
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

O mejor aún, usa una variable de entorno:

```python
# Obtener origen permitido desde variable de entorno
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:3000")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        FRONTEND_URL,
        "https://*.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

Luego agrega `FRONTEND_URL` a las variables de entorno de Railway/Render.

---

## ✅ Paso 5: Verificar que Todo Funciona

1. **Abre tu aplicación en Vercel:**
   - Ve a la URL que te dio Vercel
   - Deberías ver la interfaz de ViajeIA

2. **Prueba hacer una consulta:**
   - Completa el formulario
   - Haz una pregunta
   - Verifica que la respuesta llegue correctamente

3. **Revisa la consola del navegador:**
   - Abre las herramientas de desarrollador (F12)
   - Ve a la pestaña "Console"
   - Verifica que no haya errores de CORS

---

## 🐛 Solución de Problemas

### Error: "CORS policy"
- Verifica que la URL del frontend esté en `allow_origins` del backend
- Asegúrate de que `FRONTEND_URL` esté configurada correctamente

### Error: "Network Error"
- Verifica que `VITE_API_URL` esté configurada en Vercel
- Asegúrate de que el backend esté corriendo en Railway/Render

### El backend no inicia
- Verifica que el comando de inicio sea correcto
- Revisa los logs en Railway/Render
- Asegúrate de que todas las variables de entorno estén configuradas

---

## 📝 Notas Importantes

1. **Variables de entorno sensibles:**
   - NUNCA subas tus API keys a GitHub
   - Usa siempre variables de entorno en producción

2. **Actualizaciones:**
   - Cada vez que hagas `git push`, Vercel y Railway/Render se actualizarán automáticamente

3. **Límites gratuitos:**
   - **Vercel:** Ilimitado para proyectos personales
   - **Railway:** $5 gratis al mes (suficiente para desarrollo)
   - **Render:** Puede tardar en iniciar si no se usa (free tier)

---

## 🎉 ¡Listo!

Tu aplicación ViajeIA ahora está disponible en internet. Comparte la URL de Vercel con quien quieras.

