import { useState, useEffect } from 'react'
import axios from 'axios'
import './App.css'

// URL de la API (desarrollo local)
const API_URL = 'http://localhost:8000'

function App() {
  // Estado del formulario inicial
  const [formularioCompleto, setFormularioCompleto] = useState(false)
  const [datosViaje, setDatosViaje] = useState({
    destino: '',
    fecha: '',
    presupuesto: '',
    preferencia: ''
  })
  
  // Estado para preguntas libres
  const [pregunta, setPregunta] = useState('')
  const [respuesta, setRespuesta] = useState('')
  const [fotos, setFotos] = useState([])
  const [fotosDestino, setFotosDestino] = useState([]) // Fotos del destino para el PDF
  const [infoDestino, setInfoDestino] = useState(null)
  const [cargando, setCargando] = useState(false)
  const [historial, setHistorial] = useState([]) // Historial de conversaciones local
  
  // Estado para el historial del servidor
  const [historialServidor, setHistorialServidor] = useState([])
  const [mostrarHistorial, setMostrarHistorial] = useState(false)
  const [cargandoHistorial, setCargandoHistorial] = useState(false)
  const [conversacionesExpandidas, setConversacionesExpandidas] = useState({})
  
  // Estado para destinos guardados/favoritos
  const [destinosGuardados, setDestinosGuardados] = useState([])
  const [mostrarViajesGuardados, setMostrarViajesGuardados] = useState(false)
  
  // Cargar destinos guardados desde localStorage al iniciar
  useEffect(() => {
    const guardados = localStorage.getItem('viajeIA_destinosGuardados')
    if (guardados) {
      try {
        setDestinosGuardados(JSON.parse(guardados))
      } catch (e) {
        console.error('Error al cargar destinos guardados:', e)
      }
    }
  }, [])
  
  // Guardar destinos en localStorage cuando cambien
  useEffect(() => {
    localStorage.setItem('viajeIA_destinosGuardados', JSON.stringify(destinosGuardados))
  }, [destinosGuardados])

  const handleNuevoViaje = () => {
    // Limpiar todo y volver al formulario inicial
    setDatosViaje({
      destino: '',
      fecha: '',
      presupuesto: '',
      preferencia: ''
    })
    setFormularioCompleto(false)
    setRespuesta('')
    setFotos([])
    setFotosDestino([])
    setInfoDestino(null)
    setHistorial([])
    setPregunta('')
    setMostrarViajesGuardados(false)
  }

  const handleFormularioSubmit = (e) => {
    e.preventDefault()
    if (datosViaje.destino && datosViaje.fecha && datosViaje.presupuesto && datosViaje.preferencia) {
      setFormularioCompleto(true)
    }
  }

  const handleInputChange = (field, value) => {
    setDatosViaje(prev => ({
      ...prev,
      [field]: value
    }))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    
    if (!pregunta.trim()) {
      alert('Por favor, escribe tu pregunta')
      return
    }

    setCargando(true)
    setRespuesta('')
    setFotos([])
    setInfoDestino(null) // Limpiar infoDestino al iniciar nueva búsqueda

    try {
      // Incluir los datos del formulario inicial con la pregunta
      const preguntaConContexto = pregunta + (formularioCompleto ? 
        `\n\nContexto de mi viaje:\n- Destino: ${datosViaje.destino}\n- Fecha: ${datosViaje.fecha}\n- Presupuesto: ${datosViaje.presupuesto}\n- Preferencia: ${datosViaje.preferencia}` : '')
      
      // Preparar historial para enviar al backend (solo las últimas 10 conversaciones para no exceder tokens)
      const historialParaEnviar = historial.slice(-10).map(msg => ({
        pregunta: msg.pregunta,
        respuesta: msg.respuesta
      }))
      
      const response = await axios.post(`${API_URL}/api/planificar`, {
        pregunta: preguntaConContexto,
        historial: historialParaEnviar
      })
      
      setRespuesta(response.data.respuesta)
      const fotosRecibidas = response.data.fotos || []
      const infoDestinoRecibida = response.data.info_destino || null
      
      // Agregar la nueva conversación al historial
      setHistorial(prev => [...prev, {
        pregunta: preguntaConContexto,
        respuesta: response.data.respuesta
      }])
      
      // Logs detallados para debugging
      console.log('='.repeat(50))
      console.log('📊 DATOS RECIBIDOS DEL BACKEND:')
      console.log('📸 Fotos:', fotosRecibidas)
      console.log('📊 Info destino:', infoDestinoRecibida)
      if (infoDestinoRecibida) {
        console.log('   ✅ Clima existe:', !!infoDestinoRecibida.clima, infoDestinoRecibida.clima)
        console.log('   ✅ Moneda existe:', !!infoDestinoRecibida.moneda, infoDestinoRecibida.moneda)
        console.log('   ✅ Hora existe:', !!infoDestinoRecibida.hora, infoDestinoRecibida.hora)
      }
      console.log('='.repeat(50))
      
      setFotos(fotosRecibidas)
      // Mantener las fotos del destino para el PDF (usar las más recientes si hay)
      if (fotosRecibidas && fotosRecibidas.length > 0) {
        setFotosDestino(fotosRecibidas)
      }
      setInfoDestino(infoDestinoRecibida)
      setPregunta('')
    } catch (error) {
      console.error('Error al planificar viaje:', error)
      
      // Obtener el mensaje de error del backend si está disponible
      let mensajeError = 'Lo siento, hubo un error al procesar tu solicitud. Por favor, intenta de nuevo.'
      
      if (error.response && error.response.data && error.response.data.detail) {
        mensajeError = error.response.data.detail
      } else if (error.message) {
        mensajeError = `Error: ${error.message}`
      }
      
      setRespuesta(mensajeError)
    } finally {
      setCargando(false)
    }
  }

  const toggleFavorito = (destinoNombre) => {
    const destinoKey = destinoNombre.toLowerCase().trim()
    const destinoExistente = destinosGuardados.find(
      d => d.destino.toLowerCase().trim() === destinoKey
    )
    
    if (destinoExistente) {
      // Si el destino ya existe, cambiar su estado de favorito
      if (destinoExistente.esFavorito) {
        // Si está marcado como favorito, desmarcarlo y eliminarlo de la lista
        setDestinosGuardados(prev => prev.filter(d => d.id !== destinoExistente.id))
      } else {
        // Si no está marcado, marcarlo como favorito
        setDestinosGuardados(prev => prev.map(d => 
          d.id === destinoExistente.id
            ? { ...d, esFavorito: true }
            : d
        ))
      }
    } else {
      // Si el destino no existe en la lista, agregarlo como favorito
      // Necesitamos obtener la información actual del destino
      if (formularioCompleto && datosViaje.destino.toLowerCase().trim() === destinoKey) {
        const nuevoDestino = {
          id: Date.now(),
          destino: datosViaje.destino,
          fecha: datosViaje.fecha,
          presupuesto: datosViaje.presupuesto,
          preferencia: datosViaje.preferencia,
          infoDestino: infoDestino,
          fotos: fotos.length > 0 ? fotos : [],
          historial: historial,
          fechaConsulta: new Date().toISOString(),
          esFavorito: true
        }
        setDestinosGuardados(prev => [...prev, nuevoDestino])
      }
    }
  }
  
  const eliminarDestino = (destinoId) => {
    if (window.confirm('¿Estás seguro de que quieres eliminar este destino de tus viajes guardados?')) {
      setDestinosGuardados(prev => prev.filter(d => d.id !== destinoId))
    }
  }
  
  const cargarDestinoGuardado = (destino) => {
    setDatosViaje({
      destino: destino.destino,
      fecha: destino.fecha,
      presupuesto: destino.presupuesto,
      preferencia: destino.preferencia
    })
    setFormularioCompleto(true)
    setHistorial(destino.historial || [])
    setFotos(destino.fotos || [])
    setInfoDestino(destino.infoDestino || null)
    setMostrarViajesGuardados(false)
  }
  
  const handleDescargarPDFDesdeDestino = async (destino) => {
    if (!destino.historial || destino.historial.length === 0) {
      alert('No hay conversaciones para generar el PDF.')
      return
    }

    try {
      setCargando(true)
      
      const datosPDF = {
        destino: destino.destino,
        fecha: destino.fecha,
        presupuesto: destino.presupuesto,
        preferencia: destino.preferencia,
        historial: destino.historial,
        fotos: destino.fotos && destino.fotos.length > 0 ? destino.fotos : null
      }

      console.log('📄 Generando PDF con datos:', datosPDF)

      const response = await axios.post(
        `${API_URL}/api/descargar-pdf`,
        datosPDF,
        {
          responseType: 'blob',
        }
      )

      const url = window.URL.createObjectURL(new Blob([response.data]))
      const link = document.createElement('a')
      link.href = url
      link.setAttribute('download', `itinerario_${destino.destino.replace(/\s+/g, '_')}.pdf`)
      document.body.appendChild(link)
      link.click()
      link.remove()
      window.URL.revokeObjectURL(url)

      console.log('✅ PDF descargado exitosamente')
    } catch (error) {
      console.error('Error al descargar PDF:', error)
      alert('Hubo un error al generar el PDF. Por favor, intenta de nuevo.')
    } finally {
      setCargando(false)
    }
  }
  
  // Función para cargar el historial desde el servidor
  const cargarHistorialServidor = async () => {
    setCargandoHistorial(true)
    try {
      const response = await axios.get(`${API_URL}/api/historial`)
      setHistorialServidor(response.data.historial || [])
      console.log('📜 Historial cargado:', response.data)
    } catch (error) {
      console.error('Error al cargar historial:', error)
      alert('Error al cargar el historial. Por favor, intenta de nuevo.')
    } finally {
      setCargandoHistorial(false)
    }
  }

  // Función para toggle del historial
  const toggleHistorial = () => {
    if (!mostrarHistorial) {
      cargarHistorialServidor()
    }
    setMostrarHistorial(!mostrarHistorial)
  }

  // Función para expandir/colapsar conversación
  const toggleExpandirConversacion = (id) => {
    setConversacionesExpandidas(prev => ({
      ...prev,
      [id]: !prev[id]
    }))
  }

  // Función para copiar respuesta al portapapeles
  const copiarRespuesta = async (respuesta) => {
    try {
      await navigator.clipboard.writeText(respuesta)
      // Mostrar notificación temporal (puedes mejorar esto con un toast)
      alert('✅ Respuesta copiada al portapapeles')
    } catch (error) {
      console.error('Error al copiar:', error)
      alert('Error al copiar la respuesta')
    }
  }

  // Función para formatear fecha
  const formatearFecha = (timestamp) => {
    try {
      const fecha = new Date(timestamp)
      return fecha.toLocaleDateString('es-ES', {
        day: 'numeric',
        month: 'short',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      })
    } catch (error) {
      console.error('Error al formatear fecha:', error)
      return timestamp
    }
  }

  const handleDescargarPDF = async () => {
    if (historial.length === 0) {
      alert('No hay conversaciones para generar el PDF. Haz algunas preguntas primero.')
      return
    }

    if (!formularioCompleto) {
      alert('Por favor, completa el formulario inicial primero.')
      return
    }

    try {
      setCargando(true)
      
      // Preparar datos para el PDF
      // Usar fotosDestino si están disponibles, sino usar fotos actuales
      const fotosParaPDF = fotosDestino.length > 0 ? fotosDestino : (fotos.length > 0 ? fotos : null)
      
      const datosPDF = {
        destino: datosViaje.destino,
        fecha: datosViaje.fecha,
        presupuesto: datosViaje.presupuesto,
        preferencia: datosViaje.preferencia,
        historial: historial,
        fotos: fotosParaPDF
      }

      console.log('📄 Generando PDF con datos:', datosPDF)

      const response = await axios.post(
        `${API_URL}/api/descargar-pdf`,
        datosPDF,
        {
          responseType: 'blob', // Importante para descargar archivos
        }
      )

      // Crear un enlace temporal para descargar el PDF
      const url = window.URL.createObjectURL(new Blob([response.data]))
      const link = document.createElement('a')
      link.href = url
      link.setAttribute('download', `itinerario_${datosViaje.destino.replace(/\s+/g, '_')}.pdf`)
      document.body.appendChild(link)
      link.click()
      link.remove()
      window.URL.revokeObjectURL(url)

      console.log('✅ PDF descargado exitosamente')
    } catch (error) {
      console.error('Error al descargar PDF:', error)
      alert('Hubo un error al generar el PDF. Por favor, intenta de nuevo.')
    } finally {
      setCargando(false)
    }
  }

  // Debug: verificar estado de infoDestino
  console.log('🔍 Render - infoDestino:', infoDestino)
  console.log('🔍 Render - ¿infoDestino existe?', !!infoDestino)
  if (infoDestino) {
    console.log('🔍 Render - infoDestino.clima:', infoDestino.clima)
    console.log('🔍 Render - infoDestino.moneda:', infoDestino.moneda)
    console.log('🔍 Render - infoDestino.hora:', infoDestino.hora)
  }
  const debeMostrarPanel = infoDestino && (infoDestino.clima || infoDestino.moneda || infoDestino.hora)
  console.log('🔍 Render - ¿debe mostrar panel?', debeMostrarPanel)

  return (
    <div className="app">
      {debeMostrarPanel && (
        <div className="panel-lateral">
          <div className="panel-header">
            <h3>📍 {infoDestino.ciudad || 'Destino'}</h3>
            <button 
              className="panel-cerrar"
              onClick={() => setInfoDestino(null)}
            >
              ×
            </button>
          </div>
          
          <div className="panel-contenido">
            {/* TEMPERATURA - Primero */}
            {infoDestino.clima ? (
              <div className="info-item">
                <div className="info-icono">🌡️</div>
                <div className="info-datos">
                  <div className="info-titulo">Temperatura</div>
                  <div className="info-valor">
                    {infoDestino.clima.temperatura !== null && infoDestino.clima.temperatura !== undefined 
                      ? `${infoDestino.clima.temperatura}°C` 
                      : 'N/A'}
                    {infoDestino.clima.descripcion && infoDestino.clima.descripcion.trim() && (
                      <span className="info-descripcion"> - {infoDestino.clima.descripcion}</span>
                    )}
                  </div>
                  {infoDestino.clima.humedad !== null && infoDestino.clima.humedad !== undefined && (
                    <div className="info-subvalor">Humedad: {infoDestino.clima.humedad}%</div>
                  )}
                </div>
              </div>
            ) : null}
            
            {/* MONEDA - Segundo */}
            {infoDestino.moneda ? (
              <div className="info-item">
                <div className="info-icono">💱</div>
                <div className="info-datos">
                  <div className="info-titulo">Moneda</div>
                  <div className="info-valor">
                    {infoDestino.moneda.simbolo} {infoDestino.moneda.nombre} ({infoDestino.moneda.codigo})
                  </div>
                  <div className="info-subvalor">
                    1 {infoDestino.moneda.codigo} = ${infoDestino.moneda.cambio_usd} USD
                  </div>
                  <div className="info-subvalor">
                    1 {infoDestino.moneda.codigo} = €{infoDestino.moneda.cambio_eur} EUR
                  </div>
                </div>
              </div>
            ) : null}
            
            {/* HORA LOCAL - Tercero */}
            {infoDestino.hora ? (
              <div className="info-item">
                <div className="info-icono">🕐</div>
                <div className="info-datos">
                  <div className="info-titulo">Hora Local</div>
                  <div className="info-valor">
                    {infoDestino.hora.hora_local ? (() => {
                      try {
                        const dateStr = infoDestino.hora.hora_local;
                        const date = new Date(dateStr);
                        if (!isNaN(date.getTime())) {
                          return date.toLocaleTimeString('es-ES', { hour: '2-digit', minute: '2-digit' });
                        }
                        return dateStr.substring(11, 16) || dateStr;
                      } catch (e) {
                        console.error('Error al formatear hora:', e);
                        return infoDestino.hora.hora_local || 'N/A';
                      }
                    })() : 'N/A'}
                  </div>
                  {infoDestino.hora.utc_offset && (
                    <div className="info-subvalor">
                      UTC {infoDestino.hora.utc_offset}
                    </div>
                  )}
                  {infoDestino.hora.timezone && (
                    <div className="info-subvalor">
                      {infoDestino.hora.timezone}
                    </div>
                  )}
                </div>
              </div>
            ) : null}
          </div>
        </div>
      )}
      
      <div className="container">
        <header className="header">
          <h1 className="title">ViajeIA - Tu Asistente Personal de Viajes</h1>
          <button 
            className="button-link"
            onClick={() => setMostrarViajesGuardados(!mostrarViajesGuardados)}
            style={{ 
              color: 'white', 
              marginTop: '15px',
              fontSize: '1rem',
              textDecoration: 'none',
              background: 'rgba(255, 255, 255, 0.2)',
              padding: '8px 16px',
              borderRadius: '8px',
              border: '1px solid rgba(255, 255, 255, 0.3)',
              cursor: 'pointer'
            }}
          >
            {mostrarViajesGuardados ? '✕ Cerrar' : '⭐ Mis Viajes Guardados'} ({destinosGuardados.filter(d => d.esFavorito).length})
          </button>
        </header>

        <main className="main-content">
          {/* Sección de Viajes Guardados */}
          {mostrarViajesGuardados && (
            <div className="viajes-guardados-container">
              <h2 className="viajes-guardados-titulo">⭐ Mis Viajes Guardados</h2>
              {destinosGuardados.length === 0 ? (
                <p style={{ textAlign: 'center', color: '#666', padding: '20px' }}>
                  Aún no has guardado ningún destino como favorito. Marca una estrella ⭐ en un viaje para guardarlo.
                </p>
              ) : (
                <div className="viajes-grid">
                  {destinosGuardados
                    .filter(d => d.esFavorito) // Solo mostrar favoritos
                    .sort((a, b) => {
                      // Ordenar por fecha más reciente
                      return new Date(b.fechaConsulta) - new Date(a.fechaConsulta)
                    })
                    .map((destino) => (
                      <div key={destino.id} className="viaje-card">
                        <div className="viaje-card-header">
                          <h3 className="viaje-card-destino">
                            {destino.esFavorito && '⭐ '}
                            {destino.destino}
                          </h3>
                          <button
                            className="favorito-btn"
                            onClick={() => toggleFavorito(destino.destino)}
                            title={destino.esFavorito ? 'Quitar de favoritos' : 'Agregar a favoritos'}
                          >
                            {destino.esFavorito ? '⭐' : '☆'}
                          </button>
                        </div>
                        
                        <div className="viaje-card-info">
                          <div className="viaje-card-item">📅 {destino.fecha}</div>
                          <div className="viaje-card-item">💰 {destino.presupuesto}</div>
                          <div className="viaje-card-item">🎯 {destino.preferencia}</div>
                          {destino.infoDestino?.clima && (
                            <div className="viaje-card-item">
                              🌡️ {destino.infoDestino.clima.temperatura}°C
                            </div>
                          )}
                          {destino.historial && destino.historial.length > 0 && (
                            <div className="viaje-card-item">
                              💬 {destino.historial.length} {destino.historial.length === 1 ? 'consulta' : 'consultas'}
                            </div>
                          )}
                        </div>
                        
                        {destino.fotos && destino.fotos.length > 0 && (
                          <div className="viaje-card-foto">
                            <img 
                              src={destino.fotos[0]} 
                              alt={destino.destino}
                              className="viaje-card-imagen"
                            />
                          </div>
                        )}
                        
                        <div className="viaje-card-acciones">
                          <button
                            className="button button-small"
                            onClick={() => cargarDestinoGuardado(destino)}
                          >
                            Ver/Continuar
                          </button>
                          <button
                            className="button-link button-small"
                            onClick={() => handleDescargarPDFDesdeDestino(destino)}
                            style={{ fontSize: '0.85rem' }}
                          >
                            📥 PDF
                          </button>
                          <button
                            className="button-link button-small"
                            onClick={() => eliminarDestino(destino.id)}
                            style={{ fontSize: '0.85rem', color: '#dc3545' }}
                          >
                            🗑️ Eliminar
                          </button>
                        </div>
                      </div>
                    ))}
                </div>
              )}
            </div>
          )}
          
          {!mostrarViajesGuardados && (
            <>
              {!formularioCompleto ? (
                // Formulario inicial
                <form onSubmit={handleFormularioSubmit} className="formulario-inicial">
              <h2 className="formulario-titulo">📋 Cuéntanos sobre tu viaje</h2>
              <p className="formulario-subtitulo">Completa este formulario rápido para que Alex pueda ayudarte mejor</p>
              
              <div className="form-group">
                <label htmlFor="destino" className="label">
                  ✈️ ¿A dónde quieres viajar?
                </label>
                <input
                  type="text"
                  id="destino"
                  className="input"
                  value={datosViaje.destino}
                  onChange={(e) => handleInputChange('destino', e.target.value)}
                  placeholder="Ej: París, Italia, Colombia..."
                  required
                />
              </div>

              <div className="form-group">
                <label htmlFor="fecha" className="label">
                  📅 ¿Cuándo?
                </label>
                <input
                  type="date"
                  id="fecha"
                  className="input"
                  value={datosViaje.fecha}
                  onChange={(e) => handleInputChange('fecha', e.target.value)}
                  min={new Date().toISOString().split('T')[0]}
                  required
                />
              </div>

              <div className="form-group">
                <label htmlFor="presupuesto" className="label">
                  💰 ¿Cuál es tu presupuesto aproximado?
                </label>
                <select
                  id="presupuesto"
                  className="input"
                  value={datosViaje.presupuesto}
                  onChange={(e) => handleInputChange('presupuesto', e.target.value)}
                  required
                >
                  <option value="">Selecciona un rango</option>
                  <option value="Económico (menos de $500)">Económico (menos de $500)</option>
                  <option value="Moderado ($500 - $1,500)">Moderado ($500 - $1,500)</option>
                  <option value="Comfortable ($1,500 - $3,000)">Comfortable ($1,500 - $3,000)</option>
                  <option value="Lujo ($3,000 - $5,000)">Lujo ($3,000 - $5,000)</option>
                  <option value="Premium (más de $5,000)">Premium (más de $5,000)</option>
                </select>
              </div>

              <div className="form-group">
                <label className="label">
                  🎯 ¿Prefieres aventura, relajación o cultura?
                </label>
                <div className="radio-group">
                  <label className="radio-option">
                    <input
                      type="radio"
                      name="preferencia"
                      value="Aventura"
                      checked={datosViaje.preferencia === 'Aventura'}
                      onChange={(e) => handleInputChange('preferencia', e.target.value)}
                      required
                    />
                    <span>🏔️ Aventura</span>
                  </label>
                  <label className="radio-option">
                    <input
                      type="radio"
                      name="preferencia"
                      value="Relajación"
                      checked={datosViaje.preferencia === 'Relajación'}
                      onChange={(e) => handleInputChange('preferencia', e.target.value)}
                      required
                    />
                    <span>🏖️ Relajación</span>
                  </label>
                  <label className="radio-option">
                    <input
                      type="radio"
                      name="preferencia"
                      value="Cultura"
                      checked={datosViaje.preferencia === 'Cultura'}
                      onChange={(e) => handleInputChange('preferencia', e.target.value)}
                      required
                    />
                    <span>🏛️ Cultura</span>
                  </label>
                </div>
              </div>

              <button type="submit" className="button button-primary">
                Continuar con mi planificación ✈️
              </button>
            </form>
          ) : (
            // Formulario de preguntas libres (después del inicial)
            <>
              <div style={{ marginBottom: '20px', textAlign: 'center' }}>
                <button 
                  className="button button-primary"
                  onClick={handleNuevoViaje}
                  style={{ 
                    background: 'linear-gradient(135deg, #28a745 0%, #20c997 100%)',
                    marginBottom: '10px'
                  }}
                >
                  ✈️ Planificar un Nuevo Viaje
                </button>
              </div>
              
              <div className="datos-resumen">
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '15px' }}>
                  <h3 className="resumen-titulo">📝 Tu viaje</h3>
                  <button
                    className="favorito-btn"
                    onClick={() => toggleFavorito(datosViaje.destino)}
                    title={(() => {
                      const destinoGuardado = destinosGuardados.find(
                        d => d.destino.toLowerCase().trim() === datosViaje.destino.toLowerCase().trim() && d.esFavorito
                      )
                      return destinoGuardado ? 'Quitar de favoritos' : 'Guardar como favorito'
                    })()}
                    style={{ fontSize: '1.5rem', background: 'none', border: 'none', cursor: 'pointer', padding: '5px' }}
                  >
                    {(() => {
                      const destinoGuardado = destinosGuardados.find(
                        d => d.destino.toLowerCase().trim() === datosViaje.destino.toLowerCase().trim() && d.esFavorito
                      )
                      return destinoGuardado ? '⭐' : '☆'
                    })()}
                  </button>
                </div>
                <div className="resumen-items">
                  <span className="resumen-item">📍 {datosViaje.destino}</span>
                  <span className="resumen-item">📅 {datosViaje.fecha}</span>
                  <span className="resumen-item">💰 {datosViaje.presupuesto}</span>
                  <span className="resumen-item">🎯 {datosViaje.preferencia}</span>
                </div>
                <button 
                  className="button-link"
                  onClick={() => setFormularioCompleto(false)}
                >
                  Editar información
                </button>
              </div>

              {/* Historial de conversaciones */}
              {historial.length > 0 && (
                <div className="historial-container">
                  <h3 className="historial-titulo">💬 Historial de conversación</h3>
                  <div className="historial-mensajes">
                    {historial.map((mensaje, index) => (
                      <div key={index} className="historial-item">
                        <div className="historial-pregunta">
                          <strong>👤 Tú:</strong> {mensaje.pregunta.split('\n\nContexto')[0]}
                        </div>
                        <div className="historial-respuesta">
                          <strong>🤖 Alex:</strong>
                          <div 
                            className="historial-respuesta-texto"
                            dangerouslySetInnerHTML={{
                              __html: mensaje.respuesta
                                .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
                                .replace(/\n/g, '<br />')
                                .substring(0, 200) + (mensaje.respuesta.length > 200 ? '...' : '')
                            }}
                          />
                        </div>
                      </div>
                    ))}
                  </div>
                  <div style={{ display: 'flex', gap: '10px', marginTop: '10px' }}>
                    <button 
                      className="button-link"
                      onClick={() => setHistorial([])}
                      style={{ fontSize: '0.9rem' }}
                    >
                      🗑️ Limpiar historial
                    </button>
                    {historial.length > 0 && (
                      <button 
                        className="button button-pdf"
                        onClick={handleDescargarPDF}
                        disabled={cargando}
                      >
                        📥 Descargar mi itinerario en PDF
                      </button>
                    )}
                  </div>
                </div>
              )}

              <form onSubmit={handleSubmit} className="form">
                <div className="input-group">
                  <textarea
                    className="input"
                    value={pregunta}
                    onChange={(e) => setPregunta(e.target.value)}
                    placeholder="Escribe tu pregunta sobre tu viaje..."
                    rows="4"
                    disabled={cargando}
                  />
                </div>

                <button
                  type="submit"
                  className="button"
                  disabled={cargando}
                >
                  {cargando ? 'Planificando...' : 'Planificar mi viaje'}
                </button>
              </form>

              {/* Botón Ver Historial */}
              <div style={{ marginTop: '20px', textAlign: 'center' }}>
                <button
                  className="button button-secondary"
                  onClick={toggleHistorial}
                  disabled={cargandoHistorial}
                  style={{
                    background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
                    opacity: historialServidor.length === 0 && !mostrarHistorial ? 0.5 : 1,
                    cursor: historialServidor.length === 0 && !mostrarHistorial ? 'not-allowed' : 'pointer'
                  }}
                >
                  {cargandoHistorial ? 'Cargando...' : mostrarHistorial ? '📜 Ocultar Historial' : '📜 Ver Historial'}
                </button>
              </div>

              {/* Sección de Historial */}
              {mostrarHistorial && (
                <div className="historial-servidor-container">
                  <h3 className="historial-servidor-titulo">📜 Historial de Conversaciones</h3>
                  
                  {cargandoHistorial ? (
                    <div className="historial-servidor-cargando">
                      <p>Cargando historial...</p>
                    </div>
                  ) : historialServidor.length === 0 ? (
                    <div className="historial-servidor-vacio">
                      <p>No hay conversaciones guardadas</p>
                      <p style={{ fontSize: '0.9rem', color: '#666', marginTop: '10px' }}>
                        Realiza tu primera consulta para comenzar a construir tu historial
                      </p>
                    </div>
                  ) : (
                    <div className="historial-servidor-lista">
                      {historialServidor.map((conv) => {
                        const estaExpandida = conversacionesExpandidas[conv.id] || false
                        const preguntaTruncada = conv.pregunta.length > 100 
                          ? conv.pregunta.substring(0, 100) + '...' 
                          : conv.pregunta
                        const respuestaTruncada = conv.respuesta.length > 200 
                          ? conv.respuesta.substring(0, 200) + '...' 
                          : conv.respuesta
                        
                        return (
                          <div key={conv.id} className="conversacion-card">
                            <div className="conversacion-header">
                              <span className="conversacion-destino">
                                📍 {conv.destino || 'Consulta general'}
                              </span>
                              <span className="conversacion-timestamp">
                                {formatearFecha(conv.timestamp)}
                              </span>
                            </div>
                            
                            <div className="conversacion-content">
                              <div className="conversacion-pregunta">
                                <strong>P:</strong> {estaExpandida ? conv.pregunta : preguntaTruncada}
                              </div>
                              
                              <div className="conversacion-respuesta">
                                <strong>R:</strong>
                                <div 
                                  className="conversacion-respuesta-texto"
                                  dangerouslySetInnerHTML={{
                                    __html: (estaExpandida ? conv.respuesta : respuestaTruncada)
                                      .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
                                      .replace(/\n/g, '<br />')
                                  }}
                                />
                              </div>
                            </div>
                            
                            <div className="conversacion-actions">
                              <button
                                className="button-link button-small"
                                onClick={() => toggleExpandirConversacion(conv.id)}
                              >
                                {estaExpandida ? 'Ver menos' : 'Ver más'}
                              </button>
                              <button
                                className="button-link button-small"
                                onClick={() => copiarRespuesta(conv.respuesta)}
                              >
                                📋 Copiar
                              </button>
                            </div>
                          </div>
                        )
                      })}
                    </div>
                  )}
                </div>
              )}

              {respuesta && (
                <div className="respuesta-container">
                  {console.log('🔍 Estado de fotos en render:', fotos)}
                  {fotos && fotos.length > 0 ? (
                    <div className="fotos-container">
                      <h3 className="fotos-titulo">📸 Fotos de tu destino</h3>
                      <div className="fotos-grid">
                        {fotos.map((foto, index) => (
                          <div key={index} className="foto-item">
                            <img 
                              src={foto} 
                              alt={`Foto ${index + 1} del destino`}
                              className="foto-imagen"
                              loading="lazy"
                            />
                          </div>
                        ))}
                      </div>
                    </div>
                  ) : (
                    <div style={{padding: '10px', background: '#fff3cd', borderRadius: '5px', marginBottom: '15px'}}>
                      <small>💡 Tip: Las fotos aparecerán automáticamente cuando configures tu API key de Unsplash</small>
                    </div>
                  )}
                          <h2 className="respuesta-title">Respuesta:</h2>
                          <div 
                            className="respuesta-content"
                            dangerouslySetInnerHTML={{
                              __html: respuesta
                                .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
                                .replace(/\n/g, '<br />')
                            }}
                          />
                </div>
              )}
            </>
              )}
            </>
          )}
        </main>
      </div>
    </div>
  )
}

export default App

