# 🏠 Configuración Local - ViajeIA

## ⚠️ IMPORTANTE: Cambios de Seguridad

Después de implementar las mejoras de seguridad, **necesitas crear un archivo `.env`** con tus API keys para que el proyecto funcione en local.

---

## 🚀 Configuración Rápida (5 minutos)

### Paso 1: Crear archivo .env en backend

```bash
cd backend
cp .env.example .env
```

### Paso 2: Editar .env con tus API keys

Abre `backend/.env` y completa con tus API keys reales:

```env
# API Key de Gemini (OBLIGATORIA)
GEMINI_API_KEY=AIzaSyB1I8S8fk1uiyjEu5QINAr3u_UxWeXKMak

# API Key de OpenWeatherMap (OPCIONAL)
OPENWEATHER_API_KEY=156d60b892f1ff6169d0ca013b499ea8

# API Key de Unsplash (OPCIONAL)
UNSPLASH_ACCESS_KEY=gBK6oKE8NxyOyypl6KiyolaJ2zE2uY6za0hIGYL7ErY

# URL del frontend (desarrollo)
FRONTEND_URL=http://localhost:3000
```

**Nota:** Puedes usar temporalmente las keys que estaban en el código.

### Paso 3: Verificar que funciona

```bash
# Desde la carpeta backend
python main.py
```

Deberías ver:
```
📄 Cargando variables de entorno desde: ...
   ✅ GEMINI_API_KEY configurada
   ✅ OPENWEATHER_API_KEY configurada
   ✅ UNSPLASH_ACCESS_KEY configurada
✅ Variables de entorno cargadas
✅ Todas las variables críticas están configuradas
🚀 Iniciando servidor...
```

---

## ✅ Verificación

1. **Backend funciona:**
   ```bash
   cd backend
   python main.py
   ```
   Debería iniciar sin errores en `http://localhost:8000`

2. **Frontend funciona:**
   ```bash
   cd frontend
   npm run dev
   ```
   Debería iniciar en `http://localhost:3000`

3. **Probar la aplicación:**
   - Abre `http://localhost:3000`
   - Completa el formulario
   - Haz una pregunta
   - Verifica que todo funcione

---

## 🐛 Si algo no funciona

### Error: "GEMINI_API_KEY no está configurada"

**Solución:**
1. Verifica que `backend/.env` existe
2. Verifica que tiene `GEMINI_API_KEY=tu_key`
3. Verifica que no hay espacios alrededor del `=`
4. Reinicia el servidor

### Error: "ModuleNotFoundError: No module named 'load_env'"

**Solución:**
- El archivo `load_env.py` debe estar en la carpeta `backend/`
- Verifica que existe: `ls backend/load_env.py`

### El backend no carga las variables

**Solución:**
1. Verifica que el archivo se llama exactamente `.env` (con el punto)
2. Verifica que está en `backend/.env`
3. Verifica el formato del archivo (sin espacios extra)

---

## 📝 Notas

- El archivo `.env` está en `.gitignore`, así que no se subirá a GitHub
- Puedes usar las keys que estaban en el código para desarrollo local

---

## 🔄 Restaurar funcionamiento anterior (temporal)

Si necesitas que funcione inmediatamente sin crear `.env`, puedes temporalmente:

1. Exportar variables en la terminal:
   ```bash
   export GEMINI_API_KEY="AIzaSyB1I8S8fk1uiyjEu5QINAr3u_UxWeXKMak"
   export OPENWEATHER_API_KEY="156d60b892f1ff6169d0ca013b499ea8"
   export UNSPLASH_ACCESS_KEY="gBK6oKE8NxyOyypl6KiyolaJ2zE2uY6za0hIGYL7ErY"
   ```

2. Luego iniciar el servidor:
   ```bash
   python main.py
   ```

**Pero es mejor crear el archivo `.env`** para que sea permanente.

---

¡Tu proyecto debería funcionar perfectamente en local después de crear el `.env`! 🎉

