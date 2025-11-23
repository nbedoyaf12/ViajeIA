#!/bin/bash

# Script para iniciar todos los servidores de ViajeIA

echo "🚀 Iniciando todos los servidores de ViajeIA..."
echo ""

# Verificar que los puertos estén libres
if lsof -ti:8000 > /dev/null 2>&1; then
    echo "⚠️  Puerto 8000 ya está en uso. Cierra el servidor primero."
    echo "   Ejecuta: ./stop_servers.sh"
    exit 1
fi

if lsof -ti:3000 > /dev/null 2>&1; then
    echo "⚠️  Puerto 3000 ya está en uso. Cierra el servidor primero."
    echo "   Ejecuta: ./stop_servers.sh"
    exit 1
fi

# Iniciar backend en segundo plano
echo "📡 Iniciando backend en http://localhost:8000..."
cd backend
if [ -f "./start.sh" ]; then
    ./start.sh > ../backend.log 2>&1 &
    BACKEND_PID=$!
    echo "✅ Backend iniciado (PID: $BACKEND_PID)"
    cd ..
else
    echo "❌ No se encontró el script start.sh en backend/"
    cd ..
    exit 1
fi

# Esperar un poco a que el backend inicie
sleep 3

# Iniciar frontend en segundo plano
echo "🌐 Iniciando frontend en http://localhost:3000..."
cd frontend
if [ -f "./start.sh" ]; then
    ./start.sh > ../frontend.log 2>&1 &
    FRONTEND_PID=$!
    echo "✅ Frontend iniciado (PID: $FRONTEND_PID)"
    cd ..
else
    echo "❌ No se encontró el script start.sh en frontend/"
    cd ..
    exit 1
fi

echo ""
echo "✅ Todos los servidores han sido iniciados"
echo ""
echo "📋 URLs:"
echo "   - Frontend: http://localhost:3000"
echo "   - Backend: http://localhost:8000"
echo ""
echo "📝 Logs:"
echo "   - Backend: tail -f backend.log"
echo "   - Frontend: tail -f frontend.log"
echo ""
echo "🛑 Para detener todos los servidores: ./stop_servers.sh"

