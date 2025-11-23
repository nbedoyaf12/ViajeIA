# 🔒 Seguridad - Configuración de API Keys

## ⚠️ IMPORTANTE

**NUNCA subas tus API keys a GitHub.** Este proyecto está configurado para usar variables de entorno.

---

## 🚀 Configuración Rápida

### 1. Crear archivo .env

```bash
cd backend
cp .env.example .env
```

### 2. Editar .env

Abre `backend/.env` y completa con tus API keys reales:

```env
GEMINI_API_KEY=tu_api_key_real_aqui
OPENWEATHER_API_KEY=tu_api_key_real_aqui
UNSPLASH_ACCESS_KEY=tu_api_key_real_aqui
```

### 3. Verificar

El backend cargará automáticamente las variables al iniciar.

---

## 📋 Obtener API Keys

### Gemini API Key (OBLIGATORIA)
1. Ve a https://makersuite.google.com/app/apikey
2. Inicia sesión con tu cuenta de Google
3. Click en "Create API Key"
4. Copia la key y pégala en `.env`

### OpenWeatherMap API Key (Opcional)
1. Ve a https://openweathermap.org/api
2. Crea una cuenta gratuita
3. Ve a "API keys"
4. Copia tu key y pégala en `.env`

### Unsplash API Key (Opcional)
1. Ve a https://unsplash.com/developers
2. Crea una cuenta
3. Crea una nueva aplicación
4. Copia el "Access Key" y pégala en `.env`

---

## ✅ Verificación

El backend validará que `GEMINI_API_KEY` esté configurada al iniciar. Si falta, el servidor no iniciará.

---

**Ver `SECURITY.md` en la raíz del proyecto para más información sobre seguridad.**

