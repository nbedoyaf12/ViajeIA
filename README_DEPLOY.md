# 🚀 Guía Completa: Desplegar ViajeIA en Internet (GRATIS)

Esta guía te llevará paso a paso para poner tu aplicación ViajeIA en internet usando **Vercel** (frontend) y **Railway** o **Render** (backend), todo completamente gratis.

---

## 📋 Índice

1. [Preparación](#1-preparación)
2. [Desplegar Backend](#2-desplegar-backend)
3. [Desplegar Frontend](#3-desplegar-frontend)
4. [Configurar Variables de Entorno](#4-configurar-variables-de-entorno)
5. [Verificar y Probar](#5-verificar-y-probar)

---

## 1. Preparación

### 1.1 Subir tu código a GitHub

Si aún no tienes tu código en GitHub:

```bash
# En la carpeta del proyecto
cd /Users/nataliabedoya/Documents/Estudio/Proyectos/ia-uniandes/actividades/ViajeIA

# Inicializar Git (si no lo has hecho)
git init

# Agregar todos los archivos
git add .

# Hacer commit
git commit -m "Preparar para despliegue"

# Crear repositorio en GitHub y luego:
git remote add origin https://github.com/TU_USUARIO/viajeia.git
git branch -M main
git push -u origin main
```

**Reemplaza `TU_USUARIO` con tu usuario de GitHub.**

---

## 2. Desplegar Backend

### Opción A: Railway (Recomendado) 🚂

#### Paso 1: Crear cuenta
1. Ve a [railway.app](https://railway.app)
2. Click en "Start a New Project"
3. Inicia sesión con GitHub

#### Paso 2: Crear proyecto
1. Click en "New Project"
2. Selecciona "Deploy from GitHub repo"
3. Conecta tu repositorio `viajeia`
4. Railway detectará automáticamente que es Python

#### Paso 3: Configurar
1. En la pestaña "Settings":
   - **Root Directory:** `backend`
   - **Start Command:** `python -m uvicorn main:app --host 0.0.0.0 --port $PORT`

#### Paso 4: Variables de entorno
En "Variables", agrega:

```
GEMINI_API_KEY=AIzaSyB1I8S8fk1uiyjEu5QINAr3u_UxWeXKMak
OPENWEATHER_API_KEY=156d60b892f1ff6169d0ca013b499ea8
UNSPLASH_ACCESS_KEY=gBK6oKE8NxyOyypl6KiyolaJ2zE2uY6za0hIGYL7ErY
FRONTEND_URL=https://tu-app.vercel.app
```

**Nota:** Por ahora deja `FRONTEND_URL` vacío o con un placeholder. Lo actualizarás después de desplegar el frontend.

#### Paso 5: Obtener URL
1. Ve a "Settings" → "Domains"
2. Railway te dará una URL como: `https://viajeia-production.up.railway.app`
3. **¡Copia esta URL!** La necesitarás para el frontend

---

### Opción B: Render 🎨

#### Paso 1: Crear cuenta
1. Ve a [render.com](https://render.com)
2. Inicia sesión con GitHub

#### Paso 2: Crear Web Service
1. Click en "New" → "Web Service"
2. Conecta tu repositorio `viajeia`

#### Paso 3: Configurar
- **Name:** `viajeia-backend`
- **Environment:** `Python 3`
- **Root Directory:** `backend`
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `python -m uvicorn main:app --host 0.0.0.0 --port $PORT`

#### Paso 4: Variables de entorno
En "Environment Variables", agrega las mismas que en Railway.

#### Paso 5: Obtener URL
Render te dará: `https://viajeia-backend.onrender.com`

---

## 3. Desplegar Frontend en Vercel

### Paso 1: Crear cuenta
1. Ve a [vercel.com](https://vercel.com)
2. Click en "Sign Up"
3. Inicia sesión con GitHub

### Paso 2: Importar proyecto
1. Click en "Add New..." → "Project"
2. Selecciona tu repositorio `viajeia`
3. Vercel detectará que es un proyecto Vite

### Paso 3: Configurar proyecto
**IMPORTANTE:** Configura estos valores:

- **Framework Preset:** Vite (auto-detectado)
- **Root Directory:** `frontend` ⚠️ **CAMBIA ESTO**
- **Build Command:** `npm run build` (ya está)
- **Output Directory:** `dist` (ya está)

### Paso 4: Variables de entorno
En "Environment Variables", agrega:

```
VITE_API_URL=https://tu-backend.railway.app
```

**Reemplaza con la URL real de tu backend** (Railway o Render).

### Paso 5: Desplegar
1. Click en "Deploy"
2. Espera 1-2 minutos
3. ¡Listo! Obtendrás una URL como: `https://viajeia.vercel.app`

---

## 4. Configurar Variables de Entorno

### 4.1 Actualizar FRONTEND_URL en el backend

Después de obtener la URL de Vercel:

1. **En Railway:**
   - Ve a "Variables"
   - Actualiza `FRONTEND_URL` con tu URL de Vercel:
     ```
     FRONTEND_URL=https://viajeia.vercel.app
     ```
   - El servicio se reiniciará automáticamente

2. **En Render:**
   - Ve a "Environment"
   - Actualiza `FRONTEND_URL` con tu URL de Vercel
   - Guarda y el servicio se reiniciará

### 4.2 Verificar CORS

El backend ya está configurado para aceptar peticiones desde tu dominio de Vercel. Si tienes problemas de CORS:

1. Verifica que `FRONTEND_URL` esté correctamente configurada
2. Asegúrate de que la URL no tenga `/` al final
3. Revisa los logs del backend para ver errores

---

## 5. Verificar y Probar

### 5.1 Probar la aplicación
1. Abre tu URL de Vercel en el navegador
2. Completa el formulario inicial
3. Haz una pregunta sobre un destino
4. Verifica que la respuesta llegue correctamente

### 5.2 Revisar errores
1. Abre las herramientas de desarrollador (F12)
2. Ve a la pestaña "Console"
3. Verifica que no haya errores
4. Ve a la pestaña "Network" y verifica que las peticiones al backend funcionen

### 5.3 Probar funcionalidades
- ✅ Formulario inicial
- ✅ Consultas al asistente
- ✅ Panel lateral (temperatura, moneda, hora)
- ✅ Fotos del destino
- ✅ Historial de conversaciones
- ✅ Descarga de PDF
- ✅ Favoritos

---

## 🐛 Solución de Problemas

### Error: "CORS policy: No 'Access-Control-Allow-Origin'"
**Solución:**
1. Verifica que `FRONTEND_URL` en el backend sea exactamente tu URL de Vercel
2. Asegúrate de que no tenga `/` al final
3. Reinicia el servicio del backend

### Error: "Network Error" o "Failed to fetch"
**Solución:**
1. Verifica que `VITE_API_URL` en Vercel sea la URL correcta de tu backend
2. Asegúrate de que el backend esté corriendo (revisa los logs)
3. Verifica que la URL del backend sea HTTPS (no HTTP)

### El backend no inicia
**Solución:**
1. Revisa los logs en Railway/Render
2. Verifica que todas las variables de entorno estén configuradas
3. Asegúrate de que el comando de inicio sea correcto
4. Verifica que `requirements.txt` tenga todas las dependencias

### Las fotos no aparecen
**Solución:**
1. Verifica que `UNSPLASH_ACCESS_KEY` esté configurada
2. Revisa los logs del backend para ver errores de Unsplash

---

## 📝 Notas Importantes

### Seguridad
- ⚠️ **NUNCA** subas tus API keys a GitHub
- ✅ Usa siempre variables de entorno en producción
- ✅ El archivo `.gitignore` ya está configurado para ignorar `.env`

### Actualizaciones
- Cada vez que hagas `git push`, Vercel y Railway/Render se actualizarán automáticamente
- Los cambios pueden tardar 1-2 minutos en reflejarse

### Límites Gratuitos
- **Vercel:** Ilimitado para proyectos personales
- **Railway:** $5 gratis al mes (suficiente para desarrollo)
- **Render:** Puede tardar en iniciar si no se usa (free tier tiene "cold starts")

---

## 🎉 ¡Listo!

Tu aplicación ViajeIA ahora está disponible en internet. Comparte la URL de Vercel con quien quieras.

### URLs importantes:
- **Frontend:** `https://viajeia.vercel.app` (tu URL de Vercel)
- **Backend:** `https://tu-backend.railway.app` (tu URL de Railway/Render)

---

## 📚 Recursos Adicionales

- [Documentación de Vercel](https://vercel.com/docs)
- [Documentación de Railway](https://docs.railway.app)
- [Documentación de Render](https://render.com/docs)

---

## 💡 Tips

1. **Dominio personalizado:** Puedes agregar tu propio dominio en Vercel (gratis)
2. **Monitoreo:** Railway y Render tienen dashboards para ver el estado de tu aplicación
3. **Logs:** Revisa los logs regularmente para detectar problemas
4. **Backups:** Tu código está en GitHub, así que siempre tienes respaldo

¡Disfruta tu aplicación desplegada! 🚀

