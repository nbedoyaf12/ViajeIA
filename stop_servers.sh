#!/bin/bash

# Script para detener todos los servidores de ViajeIA

echo "🛑 Deteniendo todos los servidores de ViajeIA..."
echo ""

# Detener backend en puerto 8000
if lsof -ti:8000 > /dev/null 2>&1; then
    lsof -ti:8000 | xargs kill -9
    echo "✅ Backend en puerto 8000 cerrado"
else
    echo "ℹ️  No había servidor en puerto 8000"
fi

# Detener frontend en puerto 3000
if lsof -ti:3000 > /dev/null 2>&1; then
    lsof -ti:3000 | xargs kill -9
    echo "✅ Frontend en puerto 3000 cerrado"
else
    echo "ℹ️  No había servidor en puerto 3000"
fi

# Detener procesos de Python del backend
if pgrep -f "python.*main.py" > /dev/null 2>&1; then
    pkill -f "python.*main.py"
    echo "✅ Procesos de Python del backend cerrados"
else
    echo "ℹ️  No había procesos de Python corriendo"
fi

# Detener procesos de Vite (frontend)
if pgrep -f "vite" > /dev/null 2>&1; then
    pkill -f "vite"
    echo "✅ Procesos de Vite (frontend) cerrados"
else
    echo "ℹ️  No había procesos de Vite corriendo"
fi

echo ""
echo "✅ Todos los servidores han sido detenidos"
echo ""
echo "Para iniciar de nuevo:"
echo "  1. Backend: cd backend && ./start.sh"
echo "  2. Frontend: cd frontend && ./start.sh"

