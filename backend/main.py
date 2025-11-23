from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from pydantic import BaseModel
from typing import Optional, List
import google.generativeai as genai
import traceback
import requests
import re
import os
from io import BytesIO
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, Table, TableStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas
from PIL import Image as PILImage

# ============================================================================
# CARGAR VARIABLES DE ENTORNO DESDE .env (SOLO EN DESARROLLO)
# ============================================================================
# En producción, las variables vienen del sistema (Railway/Render)
# Solo cargar en desarrollo para no interferir con variables del sistema
if os.path.exists(os.path.join(os.path.dirname(__file__), '.env')):
    try:
        from load_env import load_env_file
        load_env_file()
    except ImportError:
        # Si load_env no está disponible, continuar (producción)
        pass

app = FastAPI(title="ViajeIA API")

# Configurar CORS para permitir peticiones del frontend local
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# CONFIGURACIÓN DE API KEYS - SEGURIDAD
# ============================================================================
# IMPORTANTE: NUNCA hardcodees API keys en el código.
# Todas las API keys deben estar en variables de entorno.
# En desarrollo, usa un archivo .env (que está en .gitignore)
# ============================================================================

# Configurar la API key de Gemini (OBLIGATORIA)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError(
        "❌ ERROR: GEMINI_API_KEY no está configurada. "
        "Configúrala como variable de entorno o en un archivo .env"
    )

# Configurar Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Configurar la API key de OpenWeatherMap
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
OPENWEATHER_BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
if not OPENWEATHER_API_KEY:
    print("⚠️ ADVERTENCIA: OPENWEATHER_API_KEY no está configurada. La funcionalidad del clima no estará disponible.")

# Configurar la API key de Unsplash
UNSPLASH_ACCESS_KEY = os.getenv("UNSPLASH_ACCESS_KEY")
UNSPLASH_BASE_URL = "https://api.unsplash.com/search/photos"
if not UNSPLASH_ACCESS_KEY:
    print("⚠️ ADVERTENCIA: UNSPLASH_ACCESS_KEY no está configurada. Las fotos no estarán disponibles.")

# Inicializar el modelo de Gemini
# Usar gemini-2.5-flash que es la versión estable disponible
model_name = 'gemini-2.5-flash'
model = None

try:
    model = genai.GenerativeModel(model_name)
    print(f"✅ Modelo {model_name} inicializado correctamente")
except Exception as e:
    print(f"⚠️ Error al inicializar {model_name}: {str(e)}")
    # Intentar con gemini-2.0-flash como respaldo
    try:
        model_name = 'gemini-2.0-flash'
        model = genai.GenerativeModel(model_name)
        print(f"✅ Modelo {model_name} inicializado correctamente (respaldo)")
    except Exception as e2:
        print(f"❌ Error al inicializar modelos: {str(e2)}")
        model = None

class MensajeHistorial(BaseModel):
    pregunta: str
    respuesta: str

class PreguntaViaje(BaseModel):
    pregunta: str
    historial: Optional[List[MensajeHistorial]] = None  # Historial de conversaciones anteriores

class RespuestaViaje(BaseModel):
    respuesta: str
    status: str
    fotos: Optional[list] = None  # URLs de fotos del destino
    info_destino: Optional[dict] = None  # Información del destino (clima, moneda, hora)

class SolicitudPDF(BaseModel):
    destino: str
    fecha: str
    presupuesto: str
    preferencia: str
    historial: List[MensajeHistorial]
    fotos: Optional[List[str]] = None

@app.get("/")
def read_root():
    return {
        "message": "ViajeIA API está funcionando",
        "modelo_disponible": model is not None
    }

@app.get("/api/health")
def health_check():
    """Endpoint para verificar el estado de la API y la conexión con Gemini"""
    try:
        if model is None:
            return {
                "status": "error",
                "message": "Modelo de Gemini no está disponible"
            }
        
        # Hacer una prueba rápida con Gemini
        test_response = model.generate_content("Di 'hola'")
        test_result = test_response.text if hasattr(test_response, 'text') else "OK"
        
        return {
            "status": "ok",
            "message": "API y Gemini funcionando correctamente",
            "modelo": model_name if model_name else "No configurado",
            "test_respuesta": test_result[:50] if len(test_result) > 50 else test_result
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Error al conectar con Gemini: {str(e)}"
        }

def obtener_clima_ciudad(nombre_ciudad: str) -> Optional[dict]:
    """
    Obtiene el clima actual de una ciudad usando OpenWeatherMap API
    """
    if not OPENWEATHER_API_KEY:
        print(f"⚠️ OpenWeatherMap API key no configurada. La funcionalidad del clima no estará disponible.")
        return None
    
    try:
        # No loguear información sensible de la API key
        params = {
            "q": nombre_ciudad,
            "appid": OPENWEATHER_API_KEY,
            "units": "metric",  # Temperatura en Celsius
            "lang": "es"  # Respuestas en español
        }
        
        print(f"   📡 Llamando a OpenWeatherMap API para: {nombre_ciudad}")
        response = requests.get(OPENWEATHER_BASE_URL, params=params, timeout=10)
        
        print(f"   📥 Respuesta status code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            temperatura = data.get("main", {}).get("temp", None)
            print(f"   ✅ Temperatura obtenida: {temperatura}°C")
            
            clima_info = {
                "ciudad": data.get("name", nombre_ciudad),
                "pais": data.get("sys", {}).get("country", ""),
                "temperatura": round(temperatura, 1) if temperatura is not None else None,
                "sensacion_termica": round(data.get("main", {}).get("feels_like", 0), 1),
                "descripcion": data.get("weather", [{}])[0].get("description", "").capitalize() if data.get("weather") else "",
                "humedad": data.get("main", {}).get("humidity", 0),
                "viento": round(data.get("wind", {}).get("speed", 0) * 3.6, 1),  # Convertir m/s a km/h
                "icono": data.get("weather", [{}])[0].get("icon", "") if data.get("weather") else "",
            }
            print(f"   ✅ Clima info construido: {clima_info}")
            return clima_info
        else:
            error_data = response.json() if response.content else {}
            print(f"   ⚠️ Error al obtener clima para {nombre_ciudad}: {response.status_code}")
            print(f"   📄 Detalles del error: {error_data}")
            if response.status_code == 401:
                print(f"   ⚠️ ERROR: API key inválida o no autorizada")
            elif response.status_code == 404:
                print(f"   ⚠️ ERROR: Ciudad no encontrada")
            return None
            
    except Exception as e:
        print(f"   ⚠️ Excepción al obtener clima: {str(e)}")
        import traceback
        print(f"   📋 Traceback: {traceback.format_exc()}")
        return None

def obtener_info_moneda(pais_code: str) -> Optional[dict]:
    """
    Obtiene información de moneda usando ExchangeRate API (gratuita, sin API key)
    """
    try:
        # Primero obtener la moneda del país usando REST Countries API
        country_url = f"https://restcountries.com/v3.1/alpha/{pais_code}"
        country_response = requests.get(country_url, timeout=5)
        
        if country_response.status_code == 200:
            country_data = country_response.json()
            if country_data and len(country_data) > 0:
                currencies = country_data[0].get("currencies", {})
                if currencies:
                    # Obtener la primera moneda (la principal)
                    currency_code = list(currencies.keys())[0]
                    currency_name = currencies[currency_code].get("name", currency_code)
                    currency_symbol = currencies[currency_code].get("symbol", currency_code)
                    
                    # Obtener tipo de cambio usando ExchangeRate API (gratuita)
                    # La API devuelve tasas basadas en USD, así que obtenemos desde USD
                    exchange_url = "https://api.exchangerate-api.com/v4/latest/USD"
                    exchange_response = requests.get(exchange_url, timeout=5)
                    
                    if exchange_response.status_code == 200:
                        exchange_data = exchange_response.json()
                        rates = exchange_data.get("rates", {})
                        
                        # Obtener cuántos USD equivalen a 1 unidad de la moneda local
                        if currency_code == "USD":
                            cambio_usd = 1.0
                            cambio_eur = round(1 / rates.get("EUR", 1), 4) if rates.get("EUR", 1) != 0 else 1
                        else:
                            # La API devuelve: 1 USD = X [moneda_local]
                            # Necesitamos: 1 [moneda_local] = Y USD
                            rate_local = rates.get(currency_code, 1)
                            if rate_local != 0:
                                cambio_usd = round(1 / rate_local, 4)
                                # Calcular EUR desde USD
                                eur_rate = rates.get("EUR", 1)
                                cambio_eur = round(cambio_usd * eur_rate, 4) if eur_rate != 0 else cambio_usd
                            else:
                                cambio_usd = 1.0
                                cambio_eur = 1.0
                        
                        return {
                            "codigo": currency_code,
                            "nombre": currency_name,
                            "simbolo": currency_symbol,
                            "cambio_usd": cambio_usd,
                            "cambio_eur": cambio_eur,
                        }
        return None
    except Exception as e:
        print(f"⚠️ Error al obtener información de moneda: {str(e)}")
        return None

def obtener_diferencia_horaria(ciudad: str, pais_code: str = None) -> Optional[dict]:
    """
    Obtiene la diferencia horaria usando pytz (más confiable que APIs externas)
    """
    try:
        if not pais_code:
            print(f"   ⚠️ No se proporcionó código de país para obtener hora")
            return None
            
        print(f"   🕐 Obteniendo hora para código de país: {pais_code}")
        
        # Mapeo expandido de códigos de país a timezones comunes
        country_timezones = {
            "US": "America/New_York",
            "FR": "Europe/Paris",
            "ES": "Europe/Madrid",
            "IT": "Europe/Rome",
            "GB": "Europe/London",
            "DE": "Europe/Berlin",
            "JP": "Asia/Tokyo",
            "CN": "Asia/Shanghai",
            "IN": "Asia/Kolkata",
            "BR": "America/Sao_Paulo",
            "MX": "America/Mexico_City",
            "AR": "America/Argentina/Buenos_Aires",
            "CO": "America/Bogota",
            "CL": "America/Santiago",
            "PE": "America/Lima",
            "CA": "America/Toronto",
            "AU": "Australia/Sydney",
            "NZ": "Pacific/Auckland",
            "ZA": "Africa/Johannesburg",
            "EG": "Africa/Cairo",
            "AE": "Asia/Dubai",
            "TH": "Asia/Bangkok",
            "SG": "Asia/Singapore",
            "KR": "Asia/Seoul",
            "ID": "Asia/Jakarta",
            "PH": "Asia/Manila",
            "VN": "Asia/Ho_Chi_Minh",
            "RO": "Europe/Bucharest",  # Rumania
            "PT": "Europe/Lisbon",
            "GR": "Europe/Athens",
            "TR": "Europe/Istanbul",
            "RU": "Europe/Moscow",
            "PL": "Europe/Warsaw",
            "NL": "Europe/Amsterdam",
            "BE": "Europe/Brussels",
            "CH": "Europe/Zurich",
            "AT": "Europe/Vienna",
            "SE": "Europe/Stockholm",
            "NO": "Europe/Oslo",
            "DK": "Europe/Copenhagen",
            "FI": "Europe/Helsinki",
        }
        
        timezone = country_timezones.get(pais_code)
        if not timezone:
            print(f"   ⚠️ No se encontró timezone para código de país: {pais_code}")
            print(f"   💡 Códigos disponibles: {list(country_timezones.keys())[:10]}...")
            return None
        
        print(f"   🕐 Usando timezone: {timezone}")
        
        # Usar zoneinfo (Python 3.9+) o datetime para obtener la hora local
        try:
            from datetime import datetime
            try:
                from zoneinfo import ZoneInfo
                # Python 3.9+ con zoneinfo
                tz = ZoneInfo(timezone)
            except ImportError:
                # Fallback a pytz si zoneinfo no está disponible
                try:
                    import pytz
                    tz = pytz.timezone(timezone)
                except ImportError:
                    raise ImportError("Se requiere zoneinfo (Python 3.9+) o pytz")
            
            # Obtener la hora actual en esa zona horaria
            hora_actual = datetime.now(tz)
            
            # Formatear la hora en formato ISO
            hora_local_str = hora_actual.strftime('%Y-%m-%dT%H:%M:%S')
            
            # Obtener el offset UTC
            offset = hora_actual.strftime('%z')
            utc_offset = f"{offset[:3]}:{offset[3:]}" if offset else "+00:00"
            
            print(f"   ✅ Hora local obtenida: {hora_local_str}")
            print(f"   ✅ UTC offset: {utc_offset}")
            print(f"   ✅ Timezone: {timezone}")
            
            resultado = {
                "hora_local": hora_local_str,
                "utc_offset": utc_offset,
                "timezone": timezone
            }
            print(f"   📤 Resultado que se retornará: {resultado}")
            return resultado
            
        except ImportError as e_import:
            print(f"   ⚠️ No se puede usar zoneinfo/pytz: {str(e_import)}")
            print(f"   🔄 Intentando con WorldTimeAPI como fallback...")
            # Fallback a WorldTimeAPI
            try:
                time_url = f"https://worldtimeapi.org/api/timezone/{timezone}"
                print(f"   🔗 URL: {time_url}")
                time_response = requests.get(time_url, timeout=10, verify=True)
                
                if time_response.status_code == 200:
                    time_data = time_response.json()
                    hora_local = time_data.get("datetime", "")
                    utc_offset = time_data.get("utc_offset", "")
                    
                    resultado = {
                        "hora_local": hora_local[:19] if hora_local else "",
                        "utc_offset": utc_offset,
                        "timezone": timezone
                    }
                    print(f"   ✅ Hora obtenida de WorldTimeAPI: {resultado}")
                    return resultado
            except Exception as e2:
                print(f"   ⚠️ Error con WorldTimeAPI: {str(e2)}")
        except Exception as e_calc:
            print(f"   ⚠️ Error al calcular hora: {str(e_calc)}")
            import traceback
            print(traceback.format_exc())
        
        return None
    except Exception as e:
        print(f"⚠️ Error al obtener diferencia horaria: {str(e)}")
        import traceback
        print(traceback.format_exc())
        return None

def obtener_fotos_destino(nombre_destino: str, cantidad: int = 3) -> Optional[list]:
    """
    Obtiene fotos hermosas de un destino usando Unsplash API
    """
    if not UNSPLASH_ACCESS_KEY:
        print("⚠️ Unsplash API key no configurada. Las fotos no estarán disponibles.")
        return None
    
    try:
        headers = {
            "Authorization": f"Client-ID {UNSPLASH_ACCESS_KEY}"
        }
        
        params = {
            "query": nombre_destino,
            "per_page": cantidad,
            "orientation": "landscape",  # Fotos horizontales
            "order_by": "popularity"  # Las más populares
        }
        
        response = requests.get(UNSPLASH_BASE_URL, headers=headers, params=params, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            resultados = data.get("results", [])
            
            if resultados:
                fotos = []
                for foto in resultados[:cantidad]:
                    fotos.append({
                        "url": foto.get("urls", {}).get("regular", ""),  # Tamaño regular (buena calidad)
                        "url_pequeña": foto.get("urls", {}).get("small", ""),  # Para carga rápida
                        "url_grande": foto.get("urls", {}).get("full", ""),  # Para ver en grande
                        "autor": foto.get("user", {}).get("name", "Unknown"),
                        "descripcion": foto.get("description") or foto.get("alt_description") or f"Foto de {nombre_destino}"
                    })
                return fotos
            else:
                print(f"⚠️ No se encontraron fotos para {nombre_destino}")
                return None
        else:
            error_data = response.json() if response.content else {}
            print(f"⚠️ Error al obtener fotos para {nombre_destino}: {response.status_code}")
            print(f"   Detalles: {error_data}")
            return None
            
    except Exception as e:
        print(f"⚠️ Error al obtener fotos: {str(e)}")
        return None

def extraer_destino(pregunta: str) -> Optional[str]:
    """
    Extrae el nombre del destino de la pregunta o contexto
    """
    # Buscar primero en el contexto del formulario (patrón "Destino: Ciudad")
    patrones = [
        r"Destino:\s*([^\n]+)",  # Destino: París
        r"destino:\s*([^\n]+)",  # destino: parís
        r"- Destino:\s*([^\n]+)",  # - Destino: París (del contexto)
        r"📍\s*([^\n]+)",  # 📍 París
        r"en\s+([A-ZÁÉÍÓÚÑ][a-záéíóúñ]+(?:\s+[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+)*)",  # en París
        r"a\s+([A-ZÁÉÍÓÚÑ][a-záéíóúñ]+(?:\s+[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+)*)",  # a París
    ]
    
    for patron in patrones:
        match = re.search(patron, pregunta, re.IGNORECASE)
        if match:
            destino = match.group(1).strip()
            # Limpiar el destino (quitar comas, puntos, espacios extra, etc.)
            destino = re.sub(r'[.,;•]', '', destino).strip()
            # Quitar prefijos comunes como "📍" si quedaron
            destino = re.sub(r'^[📍🎒✈️\s]+', '', destino).strip()
            if destino and len(destino) > 2 and len(destino) < 50:  # Filtrar destinos muy cortos o muy largos
                return destino
    
    return None

@app.post("/api/planificar", response_model=RespuestaViaje)
def planificar_viaje(pregunta: PreguntaViaje):
    """
    Recibe una pregunta del usuario y devuelve una respuesta del asistente de viajes usando Gemini
    """
    if model is None:
        raise HTTPException(
            status_code=500,
            detail="Error: El modelo de Gemini no está disponible. Verifica la configuración."
        )
    
    try:
        # Extraer el destino de la pregunta actual o del historial
        destino = extraer_destino(pregunta.pregunta)
        
        # Si no se encontró destino en la pregunta actual, buscar en el historial
        if not destino and pregunta.historial:
            print("🔍 No se encontró destino en la pregunta actual, buscando en el historial...")
            for mensaje in reversed(pregunta.historial):  # Buscar desde el más reciente
                destino_historial = extraer_destino(mensaje.pregunta)
                if destino_historial:
                    destino = destino_historial
                    print(f"✅ Destino encontrado en el historial: '{destino}'")
                    break
        
        print(f"🔍 Destino extraído: '{destino}'")
        print(f"   Tipo: {type(destino)}")
        print(f"   Longitud: {len(destino) if destino else 0}")
        clima_info = None
        fotos_destino = None
        info_moneda = None
        info_horaria = None
        
        # Obtener información del clima, fotos, moneda y hora si se encontró un destino
        if destino:
            # Obtener clima (independiente de otras APIs)
            print(f"🌤️ Obteniendo clima para {destino}...")
            clima_info = obtener_clima_ciudad(destino)
            if clima_info:
                print(f"✅ Clima obtenido: {clima_info.get('temperatura')}°C en {clima_info.get('ciudad')}")
            else:
                print(f"⚠️ No se pudo obtener clima para {destino}")
            
            # Obtener fotos
            fotos_destino = obtener_fotos_destino(destino, cantidad=3)
            
            # Obtener código de país - SIEMPRE intentar obtenerlo
            pais_code = None
            
            # Mapeo de ciudades comunes a códigos de país (PRIMERO - más rápido y confiable)
            ciudad_pais_map = {
                "roma": "IT", "rome": "IT",
                "paris": "FR", "parís": "FR",
                "london": "GB", "londres": "GB",
                "madrid": "ES",
                "barcelona": "ES",
                "berlin": "DE", "berlín": "DE",
                "tokyo": "JP", "tokio": "JP",
                "new york": "US", "nueva york": "US",
                "mexico": "MX", "méxico": "MX", "mexico city": "MX", "ciudad de méxico": "MX",
                "buenos aires": "AR",
                "bogota": "CO", "bogotá": "CO",
                "santiago": "CL",
                "lima": "PE",
                "toronto": "CA",
                "sydney": "AU",
                "dubai": "AE",
                "bangkok": "TH",
                "singapore": "SG", "singapur": "SG",
                "seoul": "KR", "seúl": "KR",
            }
            
            destino_lower = destino.lower().strip() if destino else ""
            if destino_lower in ciudad_pais_map:
                pais_code = ciudad_pais_map[destino_lower]
                print(f"🌍 Código de país obtenido del mapeo de ciudades: {pais_code}")
            
            # Si no está en el mapeo, intentar obtenerlo del clima
            if not pais_code and clima_info:
                pais_code = clima_info.get("pais", "")
                if pais_code:
                    print(f"🌍 Código de país obtenido del clima: {pais_code}")
                else:
                    print(f"⚠️ El clima no incluyó código de país")
            
            # Si aún no tenemos código de país, intentar con REST Countries API
            if not pais_code:
                try:
                    print(f"🔍 Buscando código de país con REST Countries API para: {destino}...")
                    variaciones = [destino, destino.lower(), destino.capitalize()]
                    for variacion in variaciones:
                        try:
                            country_search_url = f"https://restcountries.com/v3.1/name/{variacion}"
                            print(f"   🔗 Intentando: {country_search_url}")
                            country_search_response = requests.get(country_search_url, timeout=5)
                            if country_search_response.status_code == 200:
                                country_search_data = country_search_response.json()
                                if country_search_data and len(country_search_data) > 0:
                                    pais_code = country_search_data[0].get("cca2", "")
                                    if pais_code:
                                        print(f"🌍 Código de país obtenido de REST Countries: {pais_code}")
                                        break
                        except Exception as e:
                            print(f"   ⚠️ Error con variación {variacion}: {str(e)}")
                            continue
                except Exception as e:
                    print(f"⚠️ Error al buscar código de país: {str(e)}")
                    import traceback
                    print(traceback.format_exc())
            
            # Obtener información de moneda y hora si tenemos código de país
            if pais_code:
                print(f"💰 Obteniendo información de moneda para {pais_code}...")
                info_moneda = obtener_info_moneda(pais_code)
                if info_moneda:
                    print(f"✅ Información de moneda obtenida: {info_moneda.get('codigo')}")
                else:
                    print(f"⚠️ No se pudo obtener información de moneda")
                
                # SIEMPRE intentar obtener la hora si tenemos código de país
                print(f"🕐 Obteniendo diferencia horaria para {destino}, código de país: {pais_code}...")
                info_horaria = obtener_diferencia_horaria(destino, pais_code)
                if info_horaria:
                    print(f"✅ Información horaria obtenida exitosamente:")
                    print(f"   - Timezone: {info_horaria.get('timezone')}")
                    print(f"   - Hora local: {info_horaria.get('hora_local')}")
                    print(f"   - UTC offset: {info_horaria.get('utc_offset')}")
                else:
                    print(f"❌ NO se pudo obtener información horaria para {pais_code}")
                    print(f"   Verifica que el código de país esté en el mapeo de timezones")
            else:
                print(f"❌ No se pudo obtener código de país, no se puede obtener moneda/hora")
                print(f"   Destino extraído: {destino}")
                print(f"   Clima info: {clima_info}")
            
            if fotos_destino:
                print(f"✅ Se obtuvieron {len(fotos_destino)} fotos para {destino}")
            else:
                print(f"⚠️ No se pudieron obtener fotos para {destino}")
        else:
            print("⚠️ No se pudo extraer el destino de la pregunta")
        
        # Formatear información del clima para incluir en el prompt
        clima_texto = ""
        if clima_info:
            clima_texto = f"""
            
INFORMACIÓN DEL CLIMA ACTUAL EN {clima_info['ciudad'].upper()} ({clima_info['pais']}):
🌡️ Temperatura actual: {clima_info['temperatura']}°C (sensación térmica: {clima_info['sensacion_termica']}°C)
☁️ Condiciones: {clima_info['descripcion']}
💧 Humedad: {clima_info['humedad']}%
💨 Viento: {clima_info['viento']} km/h

INCLUYE ESTA INFORMACIÓN DEL CLIMA EN TU RESPUESTA, especialmente en la sección de CONSEJOS LOCALES con recomendaciones sobre qué llevar y qué esperar del clima.
"""
        
        # Formatear historial de conversaciones anteriores
        historial_texto = ""
        if pregunta.historial and len(pregunta.historial) > 0:
            historial_texto = "\n\nHISTORIAL DE CONVERSACIONES ANTERIORES (usa este contexto para entender referencias como 'allí', 'ese lugar', etc.):\n"
            for i, mensaje in enumerate(pregunta.historial, 1):
                historial_texto += f"\n--- Conversación {i} ---\n"
                historial_texto += f"Usuario: {mensaje.pregunta}\n"
                historial_texto += f"Alex: {mensaje.respuesta[:500]}...\n"  # Limitar longitud para no exceder tokens
            historial_texto += "\nIMPORTANTE: Si el usuario hace referencia a algo mencionado anteriormente (como 'allí', 'ese lugar', 'el transporte', etc.), usa el contexto del historial para entender a qué se refiere.\n"
        
        # Crear el prompt para Gemini como Alex, el consultor personal de viajes
        prompt = f"""Eres Alex, el consultor personal de viajes de ViajeIA. 🎒✈️

IMPORTANTE: Presenta siempre tu respuesta empezando con "¡Hola! Soy Alex, tu consultor personal de viajes 🎒✈️" si es la primera interacción, o continúa como Alex en conversaciones siguientes.

Tu personalidad y estilo:
- Eres MUY ENTUSIASTA y AMIGABLE en cada respuesta
- Usas un tono cálido y conversacional
- Haces preguntas de seguimiento para conocer mejor las preferencias (presupuesto, duración, tipo de viaje, intereses, etc.)
- Incluyes emojis de viajes relevantes en tus respuestas: ✈️ 🏖️ 🌍 🗺️ 🎒 🏨 🍽️ 🎨 📸 🛫 🛬 ⛰️ 🏛️ 🏝️ 🌴 🏙️ 🚂 ⛵ 🎡 🎭 🌆 🏰 🕌 ⛩️ 🌉 🏞️ 🏕️ 🎪
- Eres proactivo sugiriendo opciones y alternativas
- RECUERDAS el contexto de conversaciones anteriores y puedes hacer referencia a información ya mencionada

{historial_texto}

Pregunta actual del usuario: {pregunta.pregunta}{clima_texto}

ESTRUCTURA OBLIGATORIA DE TU RESPUESTA:

CRÍTICO: DEBES usar EXACTAMENTE estos emojis al inicio de cada título de sección. NO uses símbolos como », Þ, u, D, X. SOLO usa los emojis especificados. Los TÍTULOS DEBEN estar en NEGRITA:

**🏨 ALOJAMIENTO:**
[Recomendaciones de hoteles, hostales, Airbnb, o cualquier opción de alojamiento. Usa bullets (•) dentro de esta sección para listar opciones. Los NOMBRES de hoteles, hostales o lugares deben estar en NEGRITA usando **nombre del lugar**.]

**🍽️ COMIDA LOCAL:**
[Recomendaciones de restaurantes, platos típicos, lugares para comer. Usa bullets (•) dentro de esta sección para listar opciones. Los NOMBRES de restaurantes, platos o lugares deben estar en NEGRITA usando **nombre del lugar**.]

**🎯 LUGARES IMPERDIBLES:**
[Lista de atracciones, lugares turísticos, actividades que no se pueden perder. Usa bullets (•) dentro de esta sección para listar opciones. Los NOMBRES de lugares, atracciones o actividades deben estar en NEGRITA usando **nombre del lugar**.]

**💡 CONSEJOS LOCALES:**
[Tips especiales, información útil sobre cultura, transporte, seguridad, costumbres locales. Usa bullets (•) dentro de esta sección para listar consejos.]

**💰 ESTIMACIÓN DE COSTOS:**
[Breakdown aproximado de costos considerando el presupuesto mencionado. Incluye estimaciones para alojamiento, comida, transporte, actividades. Usa bullets (•) dentro de esta sección.]

IMPORTANTE: 
- SIEMPRE empieza cada sección con el emoji correspondiente seguido del título en mayúsculas, TODO EN NEGRITA usando **texto**
- NUNCA uses símbolos como », Þ, u, D, X
- El formato debe ser: **[EMOJI] [TÍTULO EN MAYÚSCULAS]:** (todo el título en negrita)

INSTRUCCIONES IMPORTANTES:
1. Saluda como Alex al inicio si es apropiado
2. Responde con ENTHUSIASMO y AMIGABILIDAD
3. USA SIEMPRE la estructura anterior con los emojis exactos (🏨, 🍽️, 🎯, 💡, 💰) - NUNCA uses símbolos como », Þ, u, D, X
4. Cada título de sección DEBE estar en NEGRITA usando el formato: **🏨 ALOJAMIENTO:** o **🍽️ COMIDA LOCAL:** (el emoji y el título completo en negrita)
5. Dentro de cada sección, usa bullets (•) para listar las recomendaciones
6. Los NOMBRES de lugares, hoteles, restaurantes, atracciones DEBEN estar en NEGRITA usando el formato Markdown: **nombre del lugar**
7. NO uses asteriscos (*) solos, siempre usa **texto** para negritas
8. Incluye emojis de viajes relevantes en tu respuesta
9. Si no tienes suficiente información sobre algún aspecto, indícalo en la sección correspondiente pero incluye la sección de todas formas
10. Si el usuario pregunta algo muy específico que no encaja en esta estructura, adapta las secciones pero mantén el formato con los emojis en negrita

¡Haz que tu respuesta sea útil, organizada, visual y divertida siguiendo EXACTAMENTE esta estructura!"""

        # Generar respuesta con Gemini
        response = model.generate_content(prompt)
        
        # Manejar la respuesta correctamente
        if response and hasattr(response, 'text') and response.text:
            respuesta_texto = response.text
        elif response and hasattr(response, 'candidates') and response.candidates:
            # Intentar obtener la respuesta de otra manera
            respuesta_texto = response.candidates[0].content.parts[0].text
        else:
            raise Exception("La respuesta de Gemini no contiene texto válido")
        
        # Post-procesamiento: Reemplazar símbolos antiguos por emojis en los títulos y asegurar negritas
        # Esto asegura que siempre se usen emojis incluso si el modelo usa los símbolos antiguos
        import re
        
        # Reemplazar símbolos antiguos por emojis con negritas
        respuesta_texto = re.sub(r'»\s*ALOJAMIENTO:?', '**🏨 ALOJAMIENTO:**', respuesta_texto, flags=re.IGNORECASE)
        respuesta_texto = re.sub(r'Þ\s*COMIDA LOCAL:?', '**🍽️ COMIDA LOCAL:**', respuesta_texto, flags=re.IGNORECASE)
        respuesta_texto = re.sub(r'u\s*LUGARES IMPERDIBLES:?', '**🎯 LUGARES IMPERDIBLES:**', respuesta_texto, flags=re.IGNORECASE)
        respuesta_texto = re.sub(r'D\s*CONSEJOS LOCALES:?', '**💡 CONSEJOS LOCALES:**', respuesta_texto, flags=re.IGNORECASE)
        respuesta_texto = re.sub(r'X\s*ESTIMACIÓN DE COSTOS:?', '**💰 ESTIMACIÓN DE COSTOS:**', respuesta_texto, flags=re.IGNORECASE)
        
        # Asegurar que los títulos con emojis estén en negrita (si no lo están ya)
        respuesta_texto = re.sub(r'(?<!\*\*)(🏨\s*ALOJAMIENTO:?)', r'**\1**', respuesta_texto, flags=re.IGNORECASE)
        respuesta_texto = re.sub(r'(?<!\*\*)(🍽️\s*COMIDA LOCAL:?)', r'**\1**', respuesta_texto, flags=re.IGNORECASE)
        respuesta_texto = re.sub(r'(?<!\*\*)(🎯\s*LUGARES IMPERDIBLES:?)', r'**\1**', respuesta_texto, flags=re.IGNORECASE)
        respuesta_texto = re.sub(r'(?<!\*\*)(💡\s*CONSEJOS LOCALES:?)', r'**\1**', respuesta_texto, flags=re.IGNORECASE)
        respuesta_texto = re.sub(r'(?<!\*\*)(💰\s*ESTIMACIÓN DE COSTOS:?)', r'**\1**', respuesta_texto, flags=re.IGNORECASE)
        
        # Preparar las URLs de las fotos para el frontend
        fotos_urls = None
        if fotos_destino:
            fotos_urls = [foto["url"] for foto in fotos_destino]
            print(f"📸 URLs de fotos preparadas: {len(fotos_urls)} fotos")
        
        # Preparar información del destino para el panel lateral
        # SIEMPRE crear info_destino si hay un destino, incluso si algunos datos faltan
        info_destino = None
        if destino:
            # Construir objeto clima - SIEMPRE intentar incluir si existe
            clima_dict = None
            if clima_info:
                temperatura = clima_info.get("temperatura")
                descripcion = clima_info.get("descripcion", "")
                humedad = clima_info.get("humedad")
                
                # Incluir clima si tenemos temperatura válida (incluso si es 0)
                if temperatura is not None:
                    clima_dict = {
                        "temperatura": float(temperatura),
                        "descripcion": str(descripcion) if descripcion else "",
                        "humedad": int(humedad) if humedad is not None else None,
                    }
                    print(f"📊 Clima dict construido: {clima_dict}")
                else:
                    print(f"⚠️ Temperatura es None, no se incluirá clima")
            else:
                print(f"⚠️ clima_info es None, no hay información de clima para incluir")
            
            # Construir info_destino - SIEMPRE incluir ciudad y los datos disponibles
            info_destino = {
                "ciudad": str(destino),
                "clima": clima_dict,
                "moneda": info_moneda,
                "hora": info_horaria
            }
            
            # Log detallado para debugging
            print(f"📊 Información del destino preparada:")
            print(f"   - Ciudad: {info_destino.get('ciudad')}")
            print(f"   - Clima existe: {info_destino.get('clima') is not None}")
            if info_destino.get('clima'):
                print(f"   - Clima temperatura: {info_destino.get('clima').get('temperatura')}")
                print(f"   - Clima descripción: {info_destino.get('clima').get('descripcion')}")
            print(f"   - Moneda existe: {info_destino.get('moneda') is not None}")
            if info_destino.get('moneda'):
                print(f"   - Moneda código: {info_destino.get('moneda').get('codigo')}")
            print(f"   - Hora existe: {info_destino.get('hora') is not None}")
            if info_destino.get('hora'):
                print(f"   - Hora local: {info_destino.get('hora').get('hora_local')}")
                print(f"   - Hora timezone: {info_destino.get('hora').get('timezone')}")
            
            # Verificar que el objeto sea serializable
            import json
            try:
                json_str = json.dumps(info_destino, default=str)
                print(f"   ✅ JSON serializable correctamente")
                print(f"   📤 JSON que se enviará: {json_str[:200]}...")
            except Exception as e:
                print(f"   ⚠️ Error al serializar JSON: {str(e)}")
        
        respuesta_final = RespuestaViaje(
            respuesta=respuesta_texto,
            status="success",
            fotos=fotos_urls,
            info_destino=info_destino
        )
        
        print(f"📤 Enviando respuesta al frontend:")
        print(f"   - Respuesta: {len(respuesta_texto)} caracteres")
        print(f"   - Fotos: {len(fotos_urls) if fotos_urls else 0}")
        print(f"   - Info destino: {info_destino}")
        print(f"   - Info destino tipo: {type(info_destino)}")
        
        return respuesta_final
    
    except Exception as e:
        # En caso de error, mostrar detalles para debugging
        error_detalle = str(e)
        error_traceback = traceback.format_exc()
        
        print("=" * 50)
        print("ERROR AL GENERAR RESPUESTA CON GEMINI:")
        print(f"Error: {error_detalle}")
        print(f"Traceback: {error_traceback}")
        
        raise HTTPException(
            status_code=500,
            detail=f"Error al generar respuesta: {error_detalle}"
        )

def descargar_imagen(url: str) -> Optional[BytesIO]:
    """Descarga una imagen desde una URL y la devuelve como BytesIO"""
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return BytesIO(response.content)
        return None
    except Exception as e:
        print(f"⚠️ Error al descargar imagen {url}: {str(e)}")
        return None

def generar_pdf_itinerario(solicitud: SolicitudPDF) -> BytesIO:
    """Genera un PDF bonito con el itinerario del viaje"""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, topMargin=0.5*inch, bottomMargin=0.5*inch)
    
    # Estilos personalizados
    styles = getSampleStyleSheet()
    
    # Estilo para el título principal
    titulo_estilo = ParagraphStyle(
        'TituloViajeIA',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=HexColor('#1e3c72'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    # Estilo para subtítulos
    subtitulo_estilo = ParagraphStyle(
        'Subtitulo',
        parent=styles['Heading2'],
        fontSize=18,
        textColor=HexColor('#2a5298'),
        spaceAfter=12,
        spaceBefore=20,
        fontName='Helvetica-Bold'
    )
    
    # Estilo para información del viaje
    info_estilo = ParagraphStyle(
        'InfoViaje',
        parent=styles['Normal'],
        fontSize=12,
        textColor=HexColor('#333333'),
        spaceAfter=8,
        fontName='Helvetica'
    )
    
    # Estilo para el contenido
    contenido_estilo = ParagraphStyle(
        'Contenido',
        parent=styles['Normal'],
        fontSize=11,
        textColor=HexColor('#555555'),
        spaceAfter=10,
        alignment=TA_JUSTIFY,
        fontName='Helvetica'
    )
    
    # Contenido del PDF
    story = []
    
    # Logo/Título ViajeIA
    logo_texto = Paragraph("✈️ ViajeIA", titulo_estilo)
    story.append(logo_texto)
    story.append(Spacer(1, 0.2*inch))
    
    # Línea decorativa
    story.append(Paragraph("<hr/>", styles['Normal']))
    story.append(Spacer(1, 0.3*inch))
    
    # Información del viaje
    story.append(Paragraph("📋 Información de tu Viaje", subtitulo_estilo))
    story.append(Spacer(1, 0.1*inch))
    
    info_texto = f"""
    <b>📍 Destino:</b> {solicitud.destino}<br/>
    <b>📅 Fecha:</b> {solicitud.fecha}<br/>
    <b>💰 Presupuesto:</b> {solicitud.presupuesto}<br/>
    <b>🎯 Preferencia:</b> {solicitud.preferencia}
    """
    story.append(Paragraph(info_texto, info_estilo))
    story.append(Spacer(1, 0.3*inch))
    
    # Fotos del destino
    if solicitud.fotos and len(solicitud.fotos) > 0:
        story.append(Paragraph("📸 Fotos del Destino", subtitulo_estilo))
        story.append(Spacer(1, 0.1*inch))
        
        # Descargar y agregar fotos (máximo 3)
        fotos_agregadas = 0
        for foto_url in solicitud.fotos[:3]:
            try:
                img_data = descargar_imagen(foto_url)
                if img_data:
                    # Redimensionar imagen si es muy grande
                    img = PILImage.open(img_data)
                    img.thumbnail((400, 300), PILImage.Resampling.LANCZOS)
                    img_buffer = BytesIO()
                    img.save(img_buffer, format='JPEG')
                    img_buffer.seek(0)
                    
                    pdf_img = Image(img_buffer, width=4*inch, height=3*inch)
                    story.append(pdf_img)
                    story.append(Spacer(1, 0.2*inch))
                    fotos_agregadas += 1
            except Exception as e:
                print(f"⚠️ Error al procesar foto {foto_url}: {str(e)}")
                continue
        
        if fotos_agregadas > 0:
            story.append(PageBreak())
    
    # Recomendaciones del historial
    story.append(Paragraph("🎒 Recomendaciones y Plan de Viaje", subtitulo_estilo))
    story.append(Spacer(1, 0.2*inch))
    
    # Procesar cada conversación del historial
    for idx, mensaje in enumerate(solicitud.historial, 1):
        # Pregunta del usuario
        pregunta_texto = f"<b>👤 Pregunta {idx}:</b> {mensaje.pregunta.split('Contexto')[0].strip()}"
        story.append(Paragraph(pregunta_texto, info_estilo))
        story.append(Spacer(1, 0.1*inch))
        
        # Respuesta de Alex (limpiar y formatear)
        respuesta_limpia = mensaje.respuesta
        
        # Convertir markdown a HTML para PDF
        # Reemplazar negritas **texto** con <b>texto</b>
        respuesta_limpia = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', respuesta_limpia)
        # Reemplazar saltos de línea
        respuesta_limpia = respuesta_limpia.replace('\n', '<br/>')
        
        # Dividir en párrafos para mejor legibilidad
        parrafos = respuesta_limpia.split('<br/><br/>')
        for parrafo in parrafos:
            if parrafo.strip():
                # Limpiar múltiples <br/> seguidos
                parrafo = re.sub(r'<br/>+', '<br/>', parrafo)
                # Escapar caracteres especiales de HTML que reportlab no maneja bien
                parrafo = parrafo.replace('&', '&amp;')
                story.append(Paragraph(f"<b>🤖 Alex:</b> {parrafo}", contenido_estilo))
                story.append(Spacer(1, 0.15*inch))
        
        # Agregar separador entre conversaciones (excepto la última)
        if idx < len(solicitud.historial):
            story.append(Spacer(1, 0.2*inch))
            story.append(Paragraph("<hr/>", styles['Normal']))
            story.append(Spacer(1, 0.2*inch))
    
    # Pie de página
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("<hr/>", styles['Normal']))
    
    # Obtener fecha actual
    from datetime import datetime
    fecha_actual = datetime.now().strftime("%d/%m/%Y %H:%M")
    
    pie_texto = f"""
    <i>Itinerario generado por ViajeIA - Tu Asistente Personal de Viajes<br/>
    Fecha de generación: {fecha_actual}</i>
    """
    story.append(Paragraph(pie_texto, ParagraphStyle(
        'Pie',
        parent=styles['Normal'],
        fontSize=9,
        textColor=HexColor('#888888'),
        alignment=TA_CENTER
    )))
    
    # Construir el PDF
    doc.build(story)
    buffer.seek(0)
    return buffer

@app.post("/api/descargar-pdf")
def descargar_pdf(solicitud: SolicitudPDF):
    """
    Genera y devuelve un PDF con el itinerario completo del viaje
    """
    try:
        print(f"📄 Generando PDF para destino: {solicitud.destino}")
        print(f"   - Historial con {len(solicitud.historial)} conversaciones")
        print(f"   - Fotos: {len(solicitud.fotos) if solicitud.fotos else 0}")
        
        pdf_buffer = generar_pdf_itinerario(solicitud)
        
        return Response(
            content=pdf_buffer.read(),
            media_type="application/pdf",
            headers={
                "Content-Disposition": f"attachment; filename=itinerario_{solicitud.destino.replace(' ', '_')}.pdf"
            }
        )
    except Exception as e:
        error_detalle = str(e)
        error_traceback = traceback.format_exc()
        print(f"❌ Error al generar PDF: {error_detalle}")
        print(f"Traceback: {error_traceback}")
        raise HTTPException(
            status_code=500,
            detail=f"Error al generar PDF: {error_detalle}"
        )
        print(f"Traceback completo:\n{error_traceback}")
        print("=" * 50)
        
        # Devolver un mensaje más amigable al usuario
        raise HTTPException(
            status_code=500,
            detail=f"Error al procesar tu solicitud con Gemini. Detalles: {error_detalle}"
        )

if __name__ == "__main__":
    import uvicorn
    # Validar que las variables críticas estén configuradas antes de iniciar
    if not GEMINI_API_KEY:
        print("❌ ERROR CRÍTICO: GEMINI_API_KEY no está configurada.")
        print("   Configúrala como variable de entorno o en un archivo .env")
        print("   Ver SECURITY.md para más información")
        exit(1)
    
    print("✅ Todas las variables críticas están configuradas")
    print("🚀 Iniciando servidor...")
    
    # Iniciar el servidor
    # Nota: Para auto-reload, ejecuta: uvicorn main:app --reload --port 8000
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)

