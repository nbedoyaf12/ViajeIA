#!/bin/bash

# Script para iniciar el backend de ViajeIA
# Este script activa el entorno virtual y ejecuta el servidor

echo "🚀 Iniciando ViajeIA Backend..."
echo ""

# Verificar si el entorno virtual existe
if [ ! -d ".venv" ]; then
    echo "📦 Creando entorno virtual..."
    python3 -m venv .venv
fi

# Activar el entorno virtual
echo "🔧 Activando entorno virtual..."
source .venv/bin/activate

# Ir a la carpeta del backend
cd backend

# Verificar si las dependencias están instaladas
if ! python -c "import fastapi" 2>/dev/null; then
    echo "📥 Instalando dependencias..."
    pip install -r requirements.txt
fi

# Ejecutar el servidor
echo "✅ Iniciando servidor en http://localhost:8000"
echo ""
python main.py

