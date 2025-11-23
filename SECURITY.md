# 🔒 Guía de Seguridad - ViajeIA

Esta guía explica las mejores prácticas de seguridad implementadas en ViajeIA.

---

## 🛡️ Protección de API Keys

### ✅ Lo que está implementado:

1. **Variables de entorno obligatorias:**
   - Todas las API keys se cargan desde variables de entorno
   - No hay API keys hardcodeadas en el código
   - El código valida que las variables estén configuradas

2. **Archivos .env ignorados:**
   - `.env` está en `.gitignore`
   - Los archivos `.env` nunca se suben a GitHub
   - Solo se incluye `.env.example` como plantilla

3. **Validación en tiempo de ejecución:**
   - El backend valida que `GEMINI_API_KEY` esté configurada al iniciar
   - Si falta, el servidor no inicia

---

## 📋 Variables de Entorno Requeridas

### Backend (Railway/Render):

#### OBLIGATORIAS:
- `GEMINI_API_KEY` - API key de Google Gemini (requerida para el asistente)

#### OPCIONALES:
- `OPENWEATHER_API_KEY` - API key de OpenWeatherMap (para clima)
- `UNSPLASH_ACCESS_KEY` - API key de Unsplash (para fotos)
- `PORT` - Puerto del servidor (desarrollo local)

---

## 🔐 Configuración en Desarrollo

### Paso 1: Crear archivo .env

En la carpeta `backend/`:

```bash
cd backend
cp .env.example .env
```

### Paso 2: Completar valores

Edita `backend/.env` y agrega tus API keys reales:

```env
GEMINI_API_KEY=tu_api_key_real_aqui
OPENWEATHER_API_KEY=tu_api_key_real_aqui
UNSPLASH_ACCESS_KEY=tu_api_key_real_aqui
```

### Paso 3: Verificar

El backend cargará automáticamente las variables desde `.env` al iniciar.

---


---

## ⚠️ Mejores Prácticas

### ✅ HACER:

1. **Usar variables de entorno siempre**
   - Nunca hardcodear API keys en el código
   - Usar `.env` en desarrollo
   - Configurar variables en la plataforma de despliegue

2. **Validar variables al iniciar**
   - El código valida que las variables críticas estén configuradas
   - El servidor no inicia si falta `GEMINI_API_KEY`

3. **No loguear información sensible**
   - No mostrar API keys completas en logs
   - Solo mostrar primeros caracteres si es necesario para debugging

4. **Usar .gitignore**
   - Asegurarse de que `.env` esté en `.gitignore`
   - Verificar antes de hacer commit

### ❌ NO HACER:

1. **NUNCA subir API keys a GitHub**
   - No hardcodear en el código
   - No subir archivos `.env`
   - No incluir en commits

2. **NUNCA compartir API keys públicamente**
   - No incluir en screenshots
   - No compartir en documentación pública
   - No incluir en mensajes de error al usuario

3. **NUNCA usar la misma API key en múltiples proyectos**
   - Cada proyecto debe tener sus propias keys
   - Facilita la rotación y revocación

---

## 🔄 Rotación de API Keys

Si una API key se compromete:

1. **Revocar la key antigua:**
   - Ve al panel de la API correspondiente
   - Revoca o elimina la key comprometida

2. **Generar nueva key:**
   - Crea una nueva API key
   - Actualiza la variable de entorno en tu archivo `.env`

3. **Verificar funcionamiento:**
   - Prueba que la aplicación funcione con la nueva key
   - Monitorea los logs por errores

---

## 📊 Monitoreo de Seguridad

### Revisar regularmente:

1. **Logs del backend:**
   - Buscar intentos de acceso no autorizado
   - Verificar que no se expongan API keys en logs

2. **Uso de APIs:**
   - Revisar el uso de cada API key
   - Detectar uso anormal o excesivo

3. **Variables de entorno:**
   - Verificar que todas estén configuradas
   - Asegurarse de que no haya valores por defecto inseguros

---

## 🛠️ Herramientas Recomendadas

1. **GitGuardian** (opcional):
   - Escanea repositorios por API keys expuestas
   - Útil para detectar leaks

2. **Environment Variable Managers:**
   - Usa archivos `.env` para desarrollo local
   - Mantén las variables seguras y nunca las subas a Git

3. **Secret Managers** (para proyectos más grandes):
   - AWS Secrets Manager
   - HashiCorp Vault
   - Azure Key Vault

---

## 📝 Checklist de Seguridad

Antes de desplegar:

- [ ] Todas las API keys están en variables de entorno
- [ ] No hay API keys hardcodeadas en el código
- [ ] `.env` está en `.gitignore`
- [ ] `.env.example` existe y está actualizado
- [ ] CORS configurado correctamente
- [ ] Logs no exponen información sensible
- [ ] El código valida variables críticas al iniciar

---

## 🆘 Si una API Key se Expone

1. **Inmediatamente:**
   - Revoca la key en el panel de la API
   - Genera una nueva key
   - Actualiza la variable de entorno en producción

2. **Revisar:**
   - Historial de commits en GitHub
   - Logs del servidor
   - Uso de la API key

3. **Prevenir:**
   - Revisar `.gitignore`
   - Educar al equipo sobre seguridad
   - Implementar pre-commit hooks si es necesario

---

## 📚 Recursos Adicionales

- [OWASP API Security](https://owasp.org/www-project-api-security/)
- [12 Factor App - Config](https://12factor.net/config)
- [GitHub Security Best Practices](https://docs.github.com/en/code-security)

---

**Última actualización:** Noviembre 2024

